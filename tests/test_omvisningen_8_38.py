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


@pytest.fixture(autouse=True)
def _den_gamle_rekkefoelgen(monkeypatch):
    """Story 8.48: testene her gjelder den gamle rekkefølgen, 1–30, som
    settes tilbake med én linje i omvisning.py. Omvisningen i to deler
    prøves i test_omvisningen_i_to_deler_8_48.py og
    test_omvisningen_i_to_deler_8_48_nettleser.py."""
    monkeypatch.setattr(omvisning, "REKKEFOELGE", omvisning.GAMMEL_REKKEFOELGE)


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
        t = tekst(_html(23, "boersometer"))
        assert "under: én rute per aksje, samlet etter bransje" in t
        assert "Trykk på en rute" not in t
        assert "for å gå rett til aksjesiden" in tekst(_html(24, "boersometer"))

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
        # Svaret på S9: knappen er en kopi fra periodevalget, med navnet den har den dagen.
        assert 'data-klon=".periodevalg li:first-child a"' in html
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
            'data-krever=".utenformerke"><span class="merket"><span class="utenformerke">Utenfor målingen</span></span><span class="forklaring">handles lite, eller er ikke målt ennå. Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.</span>'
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
    (17, "aksje", "/aksje/BRFE", "#ki-teksten form.ki-bryter", r'<form class="ki-bryter"'),
    (
        26,
        "min_liste",
        "/min-liste?vis=alle",
        "nav.visvalg a.visknapp:nth-of-type(2)",
        r'<a class="visknapp"[^>]*>Min liste',
    ),
    (27, "min_liste", "/min-liste?vis=alle", "#notatknapp", r'id="notatknapp"><svg class="ikon"'),
    (
        28,
        "folg",
        "/folg",
        ".omsetningsfilter label.valgbrikke:nth-of-type(2)",
        r'<label class="valgbrikke"[^>]*><input type="radio" name="omsetning" value="over"',
    ),
    (
        30,
        "innstillinger",
        "/innstillinger",
        "#ki-valget button.innstillingsbryter",
        r'class="innstillingsbryter" role="switch"',
    ),
    (
        30,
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
        html = _html(28, "folg")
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
        html20 = _html(21, "aksje", eksempel=eks)
        assert '<p class="notattekst">Ser på den igjen senere.</p>' in html20
        assert "Skilte seg" not in tekst(html20)

    @pytest.mark.parametrize("demo", [True, False])
    def test_setningene_som_kunne_bli_feil(self, demo):
        """Ville feilet med setningene R1–R21 fra før: «i dag» i steg 1,
        «siste børsdag» i steg 2 for en annen dag, rader uten krever, og
        «lagres på denne maskinen» i demoen."""
        eks = _eks(dag=date(2026, 10, 7))
        t1 = tekst(_html(1, "oversikt", demo=demo))
        # Gruppens svar 14.12 kl. 12:50: steg 1 begynner med setningen om OSE og
        # Signal, og spørsmålet fra R1 er tatt bort. «i dag» står fortsatt ikke der.
        assert t1.startswith("OSE står for Oslo Stock Exchange") and "i dag – og hvorfor" not in t1
        assert "Et eksempel fra onsdag 07.10" in tekst(_html(2, "oversikt", eksempel=eks, demo=demo, i_aar=2026))
        h4 = _html(4, "oversikt", demo=demo)
        assert 'data-krever="h1.overskrift mark"' in h4 and 'data-krever=".tallforklaring"' in h4
        assert "står øverst i standard rekkefølge" in tekst(_html(5, "oversikt", demo=demo))
        assert 'data-krever="#boersdagen-kort-fortalt .ki-tekst"' in _html(9, "oversikt", demo=demo)
        assert "og grå når den sto stille." in tekst(_html(11, "oversikt", demo=demo, eksempel=eks))
        assert 'data-krever=".ki .merke-ki:not(.for-haand)"' in _html(17, "aksje", demo=demo, eksempel=eks)
        h17 = _html(18, "aksje", demo=demo, eksempel=eks)
        assert 'data-krever="#signalet-dag-for-dag p.alle-sjekkene-aaret .pille"' in h17
        assert 'data-tekst-fra="#signalet-dag-for-dag p.maanedssum strong"' in h17
        assert "Måneden samlet" not in h17
        slutt = " til demoen startes på nytt." if demo else "."
        assert f"Notatene lagres bare på denne maskinen{slutt}" in tekst(_html(21, "aksje", demo=demo, eksempel=eks))
        assert f"Min liste lagres på denne maskinen{slutt}" in tekst(_html(26, "min_liste", demo=demo))
        assert f"Valgene huskes på maskinen{slutt}" in tekst(_html(30, "innstillinger", demo=demo))
        assert 'data-krever=".sorteringen input[value=&#34;omsatt&#34;]:checked"' in _html(29, "folg", demo=demo)

    def test_moerk_ramme_som_boersometeret(self):
        """Ville feilet hvis mørk ramme i steg 23 fulgte terskelen og ikke
        boersometer.ramme(), som bruker ANTALL_SJEKKER - 1 (R17)."""
        import boersometer

        assert boersometer.ramme(2) == boersometer.MOERK
        html = _html(24, "boersometer")
        # Gjennomgangen av 8.38 (BL6): styrken som pille.
        assert re.search(r'ramme-moerk"></span>\s*<span[^>]*>2 av 3<', html)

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
        t = tekst(_html(17, "aksje", demo=demo, ki_tjeneste=tjeneste, eksempel=_eks()))
        if ventet:
            assert ventet in t
        assert ("Modellen kjører lokalt" in t) == (ventet == "Modellen kjører lokalt på maskinen.")


# --- AK44–AK50 ----------------------------------------------------------------


class TestStegene:
    def test_steg_17_ringen_tar_med_maaneden(self):
        """Ville feilet hvis den store ringen bare tok med ol.uker (AK45)."""
        steg = next(s for s in omvisning.omvisningen() if s["nr"] == 18)
        assert "#signalet-dag-for-dag p.maanedssum" in steg["anker"]

    def test_steg_20_notatene(self):
        """Ville feilet hvis ringen kuttet linja «Ingen notater …», eller
        overskriften ikke skulle stå synlig over ringen (AK46)."""
        steg = next(s for s in omvisning.omvisningen() if s["nr"] == 21)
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
        html = _html(24, "boersometer")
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
        t = tekst(_html(24, "boersometer"))
        assert "opp 3 % +" in t and "under ±0,75 %" in t

    def test_steg_23_min_liste(self):
        """Ville feilet uten de to radene om stjernene (AK48)."""
        t = tekst(_html(26, "min_liste"))
        assert "i Min liste: et trykk tar den ut" in t
        assert "ikke i Min liste: et trykk tar den inn" in t

    def test_steg_25_omsetningen(self):
        """Ville feilet med «Velg [Alle] for å se resten», som bare stemmer
        når «Over 32 MNOK» er valgt (AK49, spørsmål 35, rådets feil)."""
        t = tekst(_html(28, "folg"))
        assert "viser bare aksjene grensene i sjekkene er satt for." in t
        assert "viser alle, og alle kan følges." in t
        assert "Velg" not in t

    @pytest.mark.parametrize("demo", [True, False])
    @pytest.mark.parametrize("full,bytte", [(False, False), (True, False), (False, True)])
    def test_steg_26_foelg_en_aksje(self, demo, full, bytte):
        """Ville feilet med «alle aksjene på Oslo Børs» (spørsmål 34, rådets
        feil), uten de tre gruppene, eller med taket skrevet inn (AK50)."""
        html = _html(29, "folg", demo=demo, full=full, bytte=bytte)
        t = tekst(html)
        assert ("Alle demoselskapene i lista kan følges" if demo else "Alle aksjene i lista kan følges") in t
        assert "på Oslo Børs" not in t
        # Gruppens svar 14.12 kl. 19:03–19:06: hvert merke på egen linje med setningen under, og
        # overskriftene over gruppene er borte (test_steg_29_merkene_under.py).
        assert "omvisning-gruppe" not in html
        if full:
            assert "Lista er full Taket er 18. Fjern eller bytt ut en først." in t
        assert "Utenfor målingen Omsettes under grensen appen bruker for sjekkene. Kan følges likevel." in t
        assert "ikke målt ennå Måles når appen har kall til overs. Kan følges, og merkes da «Utenfor målingen»." in t
        # Svaret på S6: med full liste står ikke raden «Venter på henting».
        if not full:
            assert ("Demoen henter ikke, så den blir stående." in t) == demo
        if not demo and not full:
            knappen = "Bytt inn" if bytte else "Følg"
            assert f"Venter på henting Vises etter {knappen}. Aksjen kommer med fra neste henting." in t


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
        steg = next(s for s in _dataene(side) if s["nr"] == 17)
        assert "I demoen er tekstene laget på forhånd." not in steg["html"]

    def test_demoen_sier_laget_paa_forhaand(self, request):
        """Ville feilet med «Modellen kjører lokalt på maskinen.» i demoen
        (spørsmål 12)."""
        side = _side(request.getfixturevalue("klient"), "/aksje/BRFE")
        steg = next(s for s in _dataene(side) if s["nr"] == 17)
        assert "I demoen er tekstene laget på forhånd." in steg["html"]
        assert "Modellen kjører lokalt" not in steg["html"]


# Gjennomgangen av 8.38 (09.12–10.12), de lave funnene i PR 2, bygget etter den
# stående regelen 08.12 kl. 21:43.
class TestGjennomgangenPr2:
    def test_alle_kopieres_uten_avkrysning(self):
        """BL5 og ECH11: ville feilet hvis kopien av «Alle» tok med
        avkrysningen fra siden, så to valg i samme gruppe så valgt ut, eller
        hvis raden sto når «Over 32 MNOK» er tom."""
        html = _html(28, "folg")
        assert 'data-klon=".omsetningsfilter label.valgbrikke:nth-of-type(1)" data-klon-uten="checked"' in html
        assert 'data-krever=".omsetningsfilter label.valgbrikke:nth-of-type(2):not(.tom)"' in html

    def test_skriptet_tar_bort_avkrysningen(self):
        """BL5: ville feilet hvis skriptet ikke tok bort avkrysningen i en
        kopi med data-klon-uten, eller kopien sto som blokk midt i setningen."""
        from pathlib import Path

        rot = Path(__file__).resolve().parents[1] / "src" / "static"
        js = (rot / "hjelp.js").read_text(encoding="utf-8")
        assert "el.dataset.klonUten" in js and ".checked = false" in js
        stil = (rot / "stil.css").read_text(encoding="utf-8")
        regel = re.search(r"\.forklaring \.omvisning-klon \{([^}]*)\}", stil)
        assert regel and "display: inline-block" in regel.group(1)

    def test_steg_23_rammene_med_styrken_som_i_tabellen(self):
        """BL6: ville feilet med «2 av 3» og «3 av 3» som ren tekst ved
        rammene, mens hjelpen for børsometeret viser dem som piller."""
        html = _html(24, "boersometer")
        assert re.search(r'ramme-moerk"></span>\s*<span class="pille to-av-tre">2 av 3</span>', html), html
        assert re.search(r'ramme-gul"></span>\s*<span class="pille tre-av-tre">3 av 3</span>', html), html

    def test_moerk_ramme_ogsaa_med_terskel_3(self):
        """TH12: med terskel 2 er terskelen og ANTALL_SJEKKER - 1 like, så
        testen over kunne ikke skille dem. Med terskel 3 står mørk ramme
        fortsatt ved 2 av 3, som boersometer.ramme()."""
        from signalberegning import Parametre

        html = _html(24, "boersometer", p=Parametre(terskel=3))
        assert re.search(r'ramme-moerk"></span>\s*<span[^>]*>2 av 3</span>', html), html

    def test_foelg_en_aksje_bare_naar_knappen_finnes(self):
        """ECH10: ville feilet hvis kortet «+ Følg en aksje» sto i steg 12 med
        full liste, der _egne.html ikke har knappen."""
        html = _html(12, "oversikt")
        kortet = re.search(
            r'<li class="omvisning-kort"[^>]*>(?:(?!</li>).)*data-klon="#dine-egne-aksjer a.knapp.hoved"', html, re.S
        ).group(0)
        assert 'data-krever="#dine-egne-aksjer a.knapp.hoved"' in kortet, kortet

    @pytest.mark.parametrize("demo", [True, False])
    def test_pila_ved_venter_paa_henting(self, demo):
        """AKF10, skrevet om etter gruppens svar 14.12 kl. 19:03–19:06: merket
        står på sin egen linje med setningen rett under, så pila mellom merket
        og teksten ved siden av er borte. Ville feilet med pila eller teksten
        ved siden av merket."""
        html = _html(29, "folg", demo=demo)
        assert "omvisning-pil" not in html
        assert re.search(
            r'<li class="omvisning-rad under"><span class="merket"><span class="omvisning-status">Venter på henting'
            r'</span></span><span class="forklaring">Vises etter Følg\. ',
            html,
        ), html


# Gruppens svar 10.12 kl. 00:05 på S1–S16 (rådet anbefalte det), funnene i PR 2.
KNAPPENE_FRA_SIDEN = {
    3: [".hjelpevindu button.lukk"],
    10: [
        ".periodevalg li:first-child a",
        ".periodevalg li:nth-child(2) a",
        ".periodevalg li:nth-child(3) a",
        ".periodevalg li.datoen",
    ],
    12: [
        "#dine-egne-aksjer a.knapp.hoved",
        '#dine-egne-aksjer form[action="/fjern"] button.knapp.liten',
        '#dine-egne-aksjer form[action="/angre"] button.knapp.liten',
    ],
    29: ["#foelgbare td.valg a.knapp"],
}


class TestSvarenePr2:
    def test_s9_ingen_knapp_tegnet_som_merke(self):
        """S9 (AKF3, regel 1 i tillegg 2): ville feilet med en knapp i boksen
        tegnet som omvisning-knapp, hvit med grå kant, i stedet for som i
        appen. Gjelder alle stegene i begge versjonene."""
        for demo, side in product(
            (True, False), ("oversikt", "aksje", "min_liste", "folg", "innstillinger", "boersometer")
        ):
            for s in omvisning.omvisningen(demo=demo, side=side, eksempel=_eks()):
                assert "omvisning-knapp" not in s["html"], (demo, side, s["nr"])

    @pytest.mark.parametrize("nr", sorted(KNAPPENE_FRA_SIDEN))
    def test_s9_knappene_er_kopier_fra_siden(self, nr):
        """S9: knappene i stegene er kopier av knappene på siden."""
        side = {3: "oversikt", 10: "oversikt", 12: "oversikt", 29: "folg"}[nr]
        html = _html(nr, side).replace("&#34;", '"')
        for velger in KNAPPENE_FRA_SIDEN[nr]:
            assert f'data-klon="{velger}"' in html, (nr, velger)

    def test_s9_knappene_ved_notatene(self):
        """S9: «Lagre notatet», «Lagre og følg med» og «Legg til» i steg 20 er
        kopier av knappene ved notatene, og «Legg til», som bare står når
        aksjen har et notat, har knappen fra appen som reserve."""
        html = _html(21, "aksje", eksempel=_eks()).replace("&#34;", '"')
        for velger in (
            ".notatknapper button:not([name])",
            '.notatknapper button[name="foelg"]',
            "form.legg-til button",
        ):
            assert f'data-klon="{velger}"' in html, velger
        assert 'data-klon-reserve="button|Legg til"' in html

    @pytest.mark.parametrize(
        ("full", "bytte", "ventet"), [(False, False, "Følg"), (False, True, "Bytt inn"), (True, False, None)]
    )
    def test_s6_gruppen_etter_et_trykk(self, full, bytte, ventet):
        """S6 (ECH8, BL8): ville feilet med «Etter et trykk på «Følg»» når
        lista er full, der det ikke finnes noen «Følg», og i et bytte, der
        knappen heter «Bytt inn»."""
        html = _html(29, "folg", demo=False, full=full, bytte=bytte).replace("&#171;", "«").replace("&#187;", "»")
        # Gruppens svar 14.12 kl. 19:03–19:06: hvert merke på egen linje med setningen under: overskriften
        # «Etter et trykk på …» er borte, og setningen under merket heter etter knappen.
        assert "Etter et trykk" not in html
        if ventet is None:
            assert "Venter på henting" not in html and "Vises etter" not in html
        else:
            assert f"Venter på henting Vises etter {ventet}. Aksjen kommer med fra neste henting." in tekst(html)

    @pytest.mark.parametrize("demo", [True, False])
    def test_s7_utenfor_maalingen_i_steg_12(self, demo):
        """S7 (ECH9): ville feilet med «handles lite» alene, mens merket også
        står på en egen aksje som ikke er målt ennå (svaret på spørsmål 40)."""
        t = tekst(_html(12, "oversikt", demo=demo))
        assert (
            "handles lite, eller er ikke målt ennå. Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer."
            in t
        )


# Gruppens svar 10.12 kl. 11:40 på spørsmål 43–46 (rådet anbefalte det).
class TestSvaret10_12:
    @pytest.mark.parametrize("demo", [True, False])
    def test_46_ikke_mindre_sikkert(self, demo):
        """Spørsmål 46 (BL11): ville feilet med «så signalet er mindre
        sikkert», som kan leses som at signalet ellers er sikkert, i steg 12
        eller i raden om merket på «Følg en aksje», eller noe annet sted i
        omvisningen. Gruppens svar 10.12 kl. 15:36: forklaringen er «Kan
        følges, men grensene i sjekkene er satt ut fra aksjer som handles
        mer.», og «ikke prøvd ut på så lite handel» står ikke igjen."""
        from pathlib import Path

        kilde = (Path(__file__).resolve().parents[1] / "src" / "omvisning.py").read_text(encoding="utf-8")
        assert "mindre sikkert" not in kilde and "prøvd ut på så lite handel" not in kilde
        sidene = {s["side"] for s in omvisning.omvisningen(demo=demo)}
        alle = " ".join(
            tekst(s["html"])
            for side in sidene
            for s in omvisning.omvisningen(side=side, demo=demo)
            if s["side"] == side
        )
        assert "mindre sikkert" not in alle
        # Gruppens svar 14.12 kl. 19:03–19:06: hvert merke på egen linje med setningen under: raden om merket
        # på «Følg en aksje» har gruppens nye setning; steg 12 har den fra 10.12.
        assert alle.count("Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.") >= 1
        assert "Omsettes under grensen appen bruker for sjekkene. Kan følges likevel." in alle
