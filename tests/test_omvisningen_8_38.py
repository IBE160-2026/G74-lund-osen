"""Story 8.38: omvisningen (spec-8-38-de-smaa-tekstene.md, AK27–AK30 og
AK40–AK50, med R1–R21 under «Tillegg 2»).

Testene er skrevet før rettingen og feilet mot koden fra før. Demoen og
den ekte versjonen lages fra testbaser under tmp_path (regel 22), og ingen
test gjør nettkall (AD-8).
"""

import re
from datetime import date, timedelta
from itertools import product

import pytest

import omvisning
from boersometer import GRENSE_LYS, GRENSE_STERK
from markedsoversikt import RETNINGSVISNING
from perioder import foerste_knapp
from signalberegning import BLANDET, INGEN, NEGATIV, POSITIV, STANDARD
from tallformat import tall
from test_omvisningen_8_37c import _vurdering, demomal, ekte, ektemal, klient, steget, tekst  # noqa: F401

RETNINGENE = (POSITIV, NEGATIV, BLANDET, INGEN)


def _eks(styrke=3, retning=POSITIV, dag=date(2026, 10, 9)):
    return omvisning.Eksempel(
        navn="Brattfjell Energi",
        symbol="BRFE",
        dag=dag,
        vurdering=_vurdering(styrke, retning),
        retning=RETNINGSVISNING[retning],
    )


def _html(nr, side, **kw) -> str:
    return next(s["html"] for s in omvisning.omvisningen(side=side, **kw) if s["nr"] == nr)


def _side(k, adresse):
    svar = k.get(adresse)
    assert svar.status_code == 200, adresse
    return svar.data.decode("utf-8")


# --- AK27–AK30: funnene i omvisningen 09.12 ----------------------------------


class TestFunnene:
    def test_steg_6_uten_rutene(self):
        """Ville feilet hvis steg 6 hadde raden om rutene i Børsometeret, som
        ikke vises på oversikten (AK27)."""
        t = tekst(_html(6, "oversikt", eksempel=_eks()))
        assert "navnene med strek i tabellene" in t
        assert "rutene i Børsometeret" not in t and "omvisning-rute" not in _html(6, "oversikt")

    def test_steg_7_tre_rader_med_merkene(self):
        """Ville feilet med «2 av 3 – hvor mange som slo ut» alene, som før
        (AK28)."""
        html = _html(7, "oversikt")
        for n, ord_ in ((3, "alle tre slo ut"), (2, "to slo ut"), (1, "én slo ut")):
            assert (
                f'<span class="merket">{omvisning.styrkepille(n)}</span><span class="forklaring">{ord_}</span>' in html
            )
        assert "hvor mange som slo ut" not in tekst(html)

    def test_steg_22_raden_om_rutene_staar(self):
        """Ville feilet hvis setningen om å trykke på en rute var lagt til i
        steg 22; steget om rutene har den (AK29, rådets retting)."""
        t = tekst(_html(22, "boersometer"))
        assert "under: én rute per aksje, samlet etter bransje" in t
        assert "Trykk på en rute" not in t
        assert "for å gå rett til aksjesiden" in tekst(_html(23, "boersometer"))

    def test_steg_10(self):
        """Ville feilet med kortene, linja eller det grå fra før (AK30)."""
        html = _html(10, "oversikt")
        t = tekst(html)
        for del_ in (
            "Siste børsdag",
            "Endringen over en periode",
            "Bla, eller velg en dag",
            "Alt på siden følger valget.",
            "«I år» er fra 1. januar, «1 år» de siste 12 månedene. Gratiskontoen hos EODHD gir kurser ett år tilbake.",
        ):
            assert del_ in t, del_
        assert 'data-tekst-fra=".periodevalg li:first-child a"' in html
        for gammel in (
            "heter «I dag», «I går» eller ukedagen",
            "Alt under følger valget",
            "Gratisversjonen av kursdataene",
        ):
            assert gammel not in t

    @pytest.mark.parametrize("dager_siden,ventet", [(0, "I dag"), (1, "I går"), (3, None)])
    def test_merket_i_steg_10_er_navnet_paa_knappen(self, dager_siden, ventet):
        """Ville feilet hvis merket ikke var navnet knappen har den dagen:
        «I dag», «I går» eller ukedagen (AK30). Knappen lages av
        foerste_knapp, og steget leser teksten fra den."""
        idag = date(2026, 12, 10)
        siste = idag - timedelta(days=dager_siden)
        navn = foerste_knapp(siste, idag)
        if ventet:
            assert navn == ventet
        else:
            assert navn not in ("I dag", "I går") and navn.lower() in (
                "mandag",
                "tirsdag",
                "onsdag",
                "torsdag",
                "fredag",
                "lørdag",
                "søndag",
            )


# --- AK40 og AK43: steg 12 ---------------------------------------------------


class TestSteg12:
    def test_tittelen(self):
        """Ville feilet med tittelen fra før (AK40)."""
        steg = next(s for s in omvisning.omvisningen() if s["nr"] == 12)
        assert steg["tittel"] == "Dine egne aksjer"
        assert steg["anker"] == ["#dine-egne-aksjer"]

    def test_teksten_og_merkene(self):
        """Ville feilet med «Egen» som ren tekst, statusene i en annen
        rekkefølge enn i appen, eller teksten fra før (AK40, AK43)."""
        html = _html(12, "oversikt")
        t = tekst(html)
        assert 'De får merket <span class="egenmerke">Egen</span>.' in html
        assert "Legg til aksjer appen skal hente, opptil 18 i alt." in t
        for kort_ in ("Legg til", "Ta ut", "Før kl. 22"):
            assert kort_ in t
        assert "Statusen følger hentingen kl. 22:" in t
        rekka = html.split('<ol class="omvisning-statusrekke">', 1)[1].split("</ol>", 1)[0]
        assert [m for m in re.findall(r"(Venter på henting|Tatt inn|Hentet)<", rekka)] == [
            "Venter på henting",
            "Tatt inn",
            "Hentet",
        ]
        assert "valgt, ikke hentet ennå" in rekka and "kursene kommer" in rekka and "står i tabellen" in rekka
        assert rekka.count("→") == 2
        assert "tas ut etter kl. 22" in t
        assert "Taket er 18. Stjernen ★ velger bare hva som står i Min liste." in t
        assert "Appen starter med" not in t and "ny i dag" not in t
        assert (
            '<span class="merket"><span class="egenmerke">Egen</span></span><span class="forklaring">du har lagt den til selv</span>'
            in html
        )
        assert (
            'data-krever=".utenformerke"><span class="merket"><span class="utenformerke">Utenfor målingen</span></span><span class="forklaring">handles lite. Kan følges, men signalet er mindre sikkert</span>'
            in html
        )

    def test_hentet_er_graatt(self):
        """Ville feilet hvis «Hentet» fikk en farge appen ikke bruker for
        ferdig, som grønn (spørsmål 30, rådets feil)."""
        from pathlib import Path

        stil = (Path(__file__).resolve().parents[1] / "src" / "static" / "stil.css").read_text(encoding="utf-8")
        regel = re.search(r"\.omvisning-status \{([^}]*)\}", stil).group(1)
        assert "var(--dempet)" in regel
        assert not re.search(r"\.omvisning-status\.hentet\s*\{", stil)

    def test_tallene_fra_konstantene(self, monkeypatch):
        """Ville feilet med 18 eller kl. 22 skrevet inn (AK40)."""
        from datetime import time

        import boersdag

        monkeypatch.setattr(omvisning, "TAK", 12)
        monkeypatch.setattr(boersdag, "TIDSGRENSE", time(21, 0))
        t = tekst(_html(12, "oversikt"))
        assert "opptil 12 i alt" in t and "Taket er 12." in t
        assert "Statusen følger hentingen kl. 21:" in t and "Før kl. 21" in t


# --- AK41: kontrollene tegnes som i appen -------------------------------------


KONTROLLENE = [
    (5, "oversikt", "/", "#aksjene button.stjerneknapp.merket", r'<button type="submit" class="stjerneknapp merket"'),
    (5, "oversikt", "/", "#aksjene button.stjerneknapp:not(.merket)", r'<button type="submit" class="stjerneknapp"'),
    (5, "oversikt", "/", "nav.visvalg a.visknapp:nth-of-type(1)", r'<a class="visknapp"[^>]*>Alle'),
    (9, "oversikt", "/", "#boersdagen-kort-fortalt form.dagsbryter", r'<form class="dagsbryter"'),
    (16, "aksje", "/aksje/BRFE", "#ki-teksten form.ki-bryter", r'<form class="ki-bryter"'),
    (
        25,
        "min_liste",
        "/min-liste?vis=alle",
        "nav.visvalg a.visknapp:nth-of-type(2)",
        r'<a class="visknapp"[^>]*>Min liste',
    ),
    (26, "min_liste", "/min-liste?vis=alle", "#notatknapp", r'id="notatknapp"><svg class="ikon"'),
    (
        27,
        "folg",
        "/folg",
        ".omsetningsfilter label.valgbrikke:nth-of-type(2)",
        r'<label class="valgbrikke"[^>]*><input type="radio" name="omsetning" value="over"',
    ),
    (
        29,
        "innstillinger",
        "/innstillinger",
        "#ki-valget button.innstillingsbryter",
        r'class="innstillingsbryter" role="switch"',
    ),
    (
        29,
        "innstillinger",
        "/innstillinger",
        "#notater-valget button.innstillingsbryter",
        r'<span class="navn">Vis notater</span>',
    ),
]


class TestKontrollene:
    @pytest.mark.parametrize("nr,side,adresse,velger,i_appen", KONTROLLENE)
    def test_kopi_av_kontrollen_i_appen(self, request, nr, side, adresse, velger, i_appen):
        """Ville feilet med knapp("Vis KI-tekst"), «★» som tegn eller
        knapp("Mine notater") i boksen, som før: kontrollen er en kopi av
        elementet på siden, med tagg, klasser, aria og SVG fra appen (AK41,
        spørsmål 37)."""
        side_html = _side(request.getfixturevalue("klient"), adresse)
        steg = next(s for s in _dataene(side_html) if s["nr"] == nr)
        assert f'data-klon="{velger}"' in steg["html"].replace("&#34;", '"'), (nr, velger)
        assert re.search(i_appen, side_html), (adresse, i_appen)

    def test_ingen_kontroll_tegnet_som_tekst(self):
        """Ville feilet med «Vis KI-tekst», «Mine notater», «Notater», «Alle»
        eller «Min liste» som omvisning-knapp, eller stjernen som tegn."""
        for side in ("oversikt", "aksje", "min_liste", "folg", "innstillinger", "boersometer"):
            for s in omvisning.omvisningen(demo=True, side=side, eksempel=_eks()):
                for navn in ("Vis KI-tekst", "Mine notater", "Notater", "Alle", "Min liste", "Innstillinger"):
                    assert f'<span class="omvisning-knapp">{navn}</span>' not in s["html"], (s["nr"], navn)
                assert "omvisning-stjerne" not in s["html"], s["nr"]

    def test_over_32_tegnes_valgt(self):
        """Ville feilet hvis «Over 32 MNOK» sto som i lista, uten ✓ og fyll
        (AK49)."""
        html = _html(27, "folg")
        assert 'data-klon=".omsetningsfilter label.valgbrikke:nth-of-type(2)" data-klon-klasse="valgt"' in html

    def test_skriptet_legger_paa_klassen(self):
        """Ville feilet hvis skriptet ikke la klassen fra data-klon-klasse på
        kopien."""
        from pathlib import Path

        js = (Path(__file__).resolve().parents[1] / "src" / "static" / "hjelp.js").read_text(encoding="utf-8")
        assert "el.dataset.klonKlasse" in js and "kopi.classList.add" in js


def _dataene(side_html: str) -> list[dict]:
    import html as h
    import json

    m = re.search(r'<div id="omvisning" hidden data-side="[^"]*" data-steg="([^"]*)"', side_html)
    assert m
    return json.loads(h.unescape(m.group(1)))


# --- AK42: fast tekst ved tall fra appen stemmer uansett utfall --------------


class TestRegel2:
    @pytest.mark.parametrize("styrke,retning", list(product(range(4), RETNINGENE)))
    def test_steg_14_og_20_for_hvert_utfall(self, styrke, retning):
        """Ville feilet med eksempelnotatet «Skilte seg ikke ut …» ved 3 av 3,
        eller den gule boksen ved færre enn 3 (AK42, AK44, AK46)."""
        if retning == INGEN and styrke:
            pytest.skip("Ingen retning har styrke 0")
        if retning != INGEN and not styrke:
            pytest.skip("En retning har minst én som slo ut")
        if retning == BLANDET and styrke < 2:
            pytest.skip("Blandet har minst to")
        eks = _eks(styrke, retning)
        html14 = _html(14, "aksje", eksempel=eks)
        assert ('class="omvisning-sum tre-av-tre"' in html14) == (styrke == 3)
        assert ("<strong>Derfor skiller den seg ut.</strong>" in html14) == (styrke >= STANDARD.terskel)
        sum_ = html14.split('<div class="omvisning-sum', 1)[1].split("</div>", 1)[0]
        assert "kjøpe eller selge" not in sum_
        assert "kjøpe eller selge" in html14.split("</div>", 1)[1]
        html20 = _html(20, "aksje", eksempel=eks)
        assert '<p class="notattekst">Ser på den igjen senere.</p>' in html20
        assert "Skilte seg" not in tekst(html20)

    @pytest.mark.parametrize("demo", [True, False])
    def test_setningene_som_kunne_bli_feil(self, demo):
        """Ville feilet med setningene R1–R21 fra før: «i dag» i steg 1,
        «siste børsdag» i steg 2 for en annen dag, rader uten krever, og
        «lagres på denne maskinen» i demoen."""
        eks = _eks(dag=date(2026, 10, 7))
        t1 = tekst(_html(1, "oversikt", demo=demo))
        assert "skilte seg ut siste børsdag – og hvorfor?" in t1 and "i dag – og hvorfor" not in t1
        assert "Et eksempel fra onsdag 07.10" in tekst(_html(2, "oversikt", eksempel=eks, demo=demo, i_aar=2026))
        h4 = _html(4, "oversikt", demo=demo)
        assert 'data-krever="h1.overskrift mark"' in h4 and 'data-krever=".tallforklaring"' in h4
        assert "står øverst i standard rekkefølge" in tekst(_html(5, "oversikt", demo=demo))
        assert 'data-krever="#boersdagen-kort-fortalt .ki-tekst"' in _html(9, "oversikt", demo=demo)
        assert "og grå når den sto stille." in tekst(_html(11, "oversikt", demo=demo, eksempel=eks))
        assert 'data-krever=".ki .merke-ki:not(.for-haand)"' in _html(16, "aksje", demo=demo, eksempel=eks)
        h17 = _html(17, "aksje", demo=demo, eksempel=eks)
        assert 'data-krever="#signalet-dag-for-dag p.alle-sjekkene-aaret .pille"' in h17
        assert 'data-tekst-fra="#signalet-dag-for-dag p.maanedssum strong"' in h17
        assert "Måneden samlet" not in h17
        slutt = " til demoen startes på nytt." if demo else "."
        assert f"Notatene lagres bare på denne maskinen{slutt}" in tekst(_html(20, "aksje", demo=demo, eksempel=eks))
        assert f"Min liste lagres på denne maskinen{slutt}" in tekst(_html(25, "min_liste", demo=demo))
        assert f"Valgene huskes på maskinen{slutt}" in tekst(_html(29, "innstillinger", demo=demo))
        assert 'data-krever=".sorteringen input[value=&#34;omsatt&#34;]:checked"' in _html(28, "folg", demo=demo)

    def test_moerk_ramme_som_boersometeret(self):
        """Ville feilet hvis mørk ramme i steg 23 fulgte terskelen og ikke
        boersometer.ramme(), som bruker ANTALL_SJEKKER - 1 (R17)."""
        import boersometer

        assert boersometer.ramme(2) == boersometer.MOERK
        html = _html(23, "boersometer")
        assert re.search(r'ramme-moerk"></span><span>2 av 3<', html)

    @pytest.mark.parametrize(
        "demo,tjeneste,ventet",
        [
            (True, "lokal", "I demoen er tekstene laget på forhånd."),
            (False, "lokal", "Modellen kjører lokalt på maskinen."),
            (False, "gemini", "Modellen kjører hos Gemini, med nøkkelen din."),
            (False, "", None),
        ],
    )
    def test_det_graa_i_steg_16_foelger_tjenesten(self, demo, tjeneste, ventet):
        """Ville feilet med «Modellen kjører lokalt på maskinen.» med en
        nøkkel til Gemini eller i demoen (spørsmål 12)."""
        t = tekst(_html(16, "aksje", demo=demo, ki_tjeneste=tjeneste, eksempel=_eks()))
        if ventet:
            assert ventet in t
        assert ("Modellen kjører lokalt" in t) == (ventet == "Modellen kjører lokalt på maskinen.")


# --- AK44–AK50 ----------------------------------------------------------------


class TestStegene:
    def test_steg_17_ringen_tar_med_maaneden(self):
        """Ville feilet hvis den store ringen bare tok med ol.uker (AK45)."""
        steg = next(s for s in omvisning.omvisningen() if s["nr"] == 17)
        assert "#signalet-dag-for-dag p.maanedssum" in steg["anker"]

    def test_steg_20_notatene(self):
        """Ville feilet hvis ringen kuttet linja «Ingen notater …», eller
        overskriften ikke skulle stå synlig over ringen (AK46)."""
        steg = next(s for s in omvisning.omvisningen() if s["nr"] == 20)
        assert "#mine-notater > p.uten" in steg["anker"]
        assert steg["over"] == ["#notater-tittel"]

    def test_skriptet_rullar_med_over(self):
        """Ville feilet hvis skriptet ikke tok med «over» når siden rulles."""
        from pathlib import Path

        js = (Path(__file__).resolve().parents[1] / "src" / "static" / "hjelp.js").read_text(encoding="utf-8")
        assert "(s.over || [])" in js

    def test_steg_21_rutene(self):
        """Ville feilet med «grønn opp, rød ned; mørk = 2 % eller mer» som før,
        uten de små rutene med klassene fra børsometeret (AK47, spørsmål
        33)."""
        html = _html(23, "boersometer")
        t = tekst(html)
        for k in (
            "trinn-opp",
            "trinn-lys-opp",
            "trinn-noeytral",
            "trinn-lys-ned",
            "trinn-ned",
            "ramme-moerk",
            "ramme-gul",
        ):
            assert k in html, k
        from boersometer import _noeyaktig

        sterk, lys = tall(GRENSE_STERK, "grense"), tall(GRENSE_LYS, "grense", desimaler=_noeyaktig(GRENSE_LYS))
        for d in (f"opp {sterk} +", f"opp {lys} +", f"under ±{lys}", f"ned {lys} +", f"ned {sterk} +"):
            # tekst() leser hardt mellomrom som vanlig mellomrom.
            assert d.replace("\u00a0", " ") in t, d
        assert "mer handel enn vanlig gir større rute" in t
        assert "For en periode er alle like store." in t
        assert "3 av 3" in t and "2 av 3" in t
        assert "grønn opp, rød ned" not in t

    def test_steg_21_grensene_fra_konstantene(self, monkeypatch):
        """Ville feilet med 2 og 0,5 skrevet inn (AK47)."""
        monkeypatch.setattr(omvisning, "GRENSE_STERK", 3.0)
        monkeypatch.setattr(omvisning, "GRENSE_LYS", 0.75)
        t = tekst(_html(23, "boersometer"))
        assert "opp 3 % +" in t and "under ±0,75 %" in t

    def test_steg_23_min_liste(self):
        """Ville feilet uten de to radene om stjernene (AK48)."""
        t = tekst(_html(25, "min_liste"))
        assert "i Min liste: trykk for å ta den ut" in t
        assert "ikke i Min liste: trykk for å ta den inn" in t

    def test_steg_25_omsetningen(self):
        """Ville feilet med «Velg [Alle] for å se resten», som bare stemmer
        når «Over 32 MNOK» er valgt (AK49, spørsmål 35, rådets feil)."""
        t = tekst(_html(27, "folg"))
        assert "viser bare aksjene grensene i sjekkene er satt for." in t
        assert "viser alle, og alle kan følges." in t
        assert "Velg" not in t

    @pytest.mark.parametrize("demo", [True, False])
    @pytest.mark.parametrize("full,bytte", [(False, False), (True, False), (False, True)])
    def test_steg_26_foelg_en_aksje(self, demo, full, bytte):
        """Ville feilet med «alle aksjene på Oslo Børs» (spørsmål 34, rådets
        feil), uten de tre gruppene, eller med taket skrevet inn (AK50)."""
        html = _html(28, "folg", demo=demo, full=full, bytte=bytte)
        t = tekst(html)
        assert ("Alle demoselskapene i lista kan følges" if demo else "Alle aksjene i lista kan følges") in t
        assert "på Oslo Børs" not in t
        for gruppe in ("Til høyre på hver rad", "Ved navnet og omsetningen", "Etter et trykk på «Følg»"):
            assert f'<p class="omvisning-gruppe">{gruppe}</p>' in html.replace("&#171;", "«").replace("&#187;", "»"), (
                gruppe
            )
        if full:
            assert "Lista er full taket er 18. Fjern eller bytt ut en først." in t
        assert "handles lite. Kan følges, men signalet er mindre sikkert" in t
        assert "måles når appen har kall til overs. Kan følges likevel, og merkes «Utenfor målingen» da." in t
        assert ("demoen henter ikke" in t) == demo
        if not demo:
            assert "Venter på henting med fra neste henting" in t


# --- Sidene i begge versjonene ------------------------------------------------


class TestSidene:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_maaneden_uten_vurdering_har_klassen(self, request, versjon):
        """Ville feilet hvis raden om måneden ikke kunne falle bort uten
        vurderte dager (R13)."""
        from pathlib import Path

        mal = (Path(__file__).resolve().parents[1] / "src" / "templates" / "aksje.html").read_text(encoding="utf-8")
        assert '<p class="maanedssum uten-vurdering">' in mal
        side = _side(request.getfixturevalue(versjon), "/aksje/BRFE")
        assert 'class="maanedssum' in side

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_steg_12_paa_oversikten(self, request, versjon):
        """Ville feilet hvis steg 12 manglet i en av versjonene (AK40)."""
        side = _side(request.getfixturevalue(versjon), "/")
        steg = next(s for s in _dataene(side) if s["nr"] == 12)
        assert steg["tittel"] == "Dine egne aksjer"
        assert "Statusen følger hentingen" in steg["html"]

    def test_tjenesten_fra_siden(self, request):
        """Ville feilet hvis appen ikke ga omvisningen tjenesten bak teksten
        (spørsmål 12): uten tekst står ikke setningen."""
        side = _side(request.getfixturevalue("ekte"), "/aksje/BRFE")
        steg = next(s for s in _dataene(side) if s["nr"] == 16)
        assert "I demoen er tekstene laget på forhånd." not in steg["html"]

    def test_demoen_sier_laget_paa_forhaand(self, request):
        """Ville feilet med «Modellen kjører lokalt på maskinen.» i demoen
        (spørsmål 12)."""
        side = _side(request.getfixturevalue("klient"), "/aksje/BRFE")
        steg = next(s for s in _dataene(side) if s["nr"] == 16)
        assert "I demoen er tekstene laget på forhånd." in steg["html"]
        assert "Modellen kjører lokalt" not in steg["html"]
