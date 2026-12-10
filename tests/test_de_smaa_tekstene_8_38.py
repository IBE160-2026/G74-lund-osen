"""Story 8.38: de små tekstene.

Spesifikasjonen er spec-8-38-de-smaa-tekstene.md, med gruppens svar 09.12
kl. 20:50. Testene er skrevet før rettingen og feilet mot koden fra før.
Demoen lages i en midlertidig mappe, og den ekte versjonen fra en testbase
under tmp_path (regel 22). Ingen nettkall (AD-8).

Del 1 av PR-ene er merkene i hjelpen (AK24–AK26).
"""

import re
from html.parser import HTMLParser

import pytest

import app as app_modul
import hjelpetekster as ht
from markedsoversikt import RETNINGSVISNING, SJEKKBOKSTAVER, UKJENT_RETNING
from signalberegning import BLANDET, INGEN, NEGATIV, POSITIV, STANDARD, Parametre
from test_vis_meg_rundt_8_26 import _side, ekte, klient, mal  # noqa: F401

ANTALL = ht.ANTALL_SJEKKER


def _makroene():
    """Makroene i _brikker.html, de samme som tabellen bruker."""
    with app_modul.app.app_context():
        return app_modul.app.jinja_env.get_template("_brikker.html").module


def _vinduet(side: str, id_: str) -> str:
    return side.split(f'<div id="{id_}" class="hjelpevindu" popover>', 1)[1].split('<p class="lukkes">', 1)[0]


class _UtenMerker(HTMLParser):
    """Teksten i et stykke HTML uten det som står i <span class="merkefelt">."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.dybde = 0
        self.deler = []

    def handle_starttag(self, tag, attrs):
        if self.dybde or (tag == "span" and ("class", "merkefelt") in attrs):
            self.dybde += 1 if tag == "span" else 0

    def handle_endtag(self, tag):
        if self.dybde and tag == "span":
            self.dybde -= 1

    def handle_data(self, data):
        if not self.dybde:
            self.deler.append(data)


def uten_merker(html: str) -> str:
    p = _UtenMerker()
    p.feed(html)
    return re.sub(r"\s+", " ", " ".join(p.deler)).strip()


def _merkerad(merke_html: str, tekst: str) -> str:
    return f'<p class="merkerad"><span class="merkefelt">{merke_html}</span> {tekst}</p>'


# --- AK24: hjelpen for Signalstyrke ----------------------------------------


STYRKEVINDUENE = [
    ("klient", "/", "hjelp-signalstyrke"),
    ("klient", "/min-liste", "hjelp-signalstyrke"),
    ("klient", "/aksje/BRFE", "hjelp-styrke"),
    ("ekte", "/", "hjelp-signalstyrke"),
    ("ekte", "/aksje/EQNR", "hjelp-styrke"),
]


class TestSignalstyrkenMedMerker:
    @pytest.mark.parametrize("versjon,adresse,id_", STYRKEVINDUENE)
    def test_tre_rader_med_merkene_fra_tabellen(self, request, versjon, adresse, id_):
        """Ville feilet hvis vinduet ikke hadde de tre radene «3 av 3» med ring,
        «2 av 3» og «1 av 3», laget av makroen styrke() som tabellen bruker,
        som vinduet fra før med «Uten ring: 0 eller 1 av 3.» (AK24)."""
        m = _makroene()
        vinduet = _vinduet(_side(request.getfixturevalue(versjon), adresse), id_)
        rader = [
            _merkerad(str(m.styrke(3, 3, 2)), "alle tre slo ut"),
            _merkerad(str(m.styrke(2, 3, 2)), "to slo ut: står under «Skilte seg ut»"),
            _merkerad(str(m.styrke(1, 3, 2)), "én slo ut, uten ring"),
        ]
        plass = [vinduet.find(r) for r in rader]
        assert all(p >= 0 for p in plass), (adresse, vinduet)
        assert plass == sorted(plass)
        assert '<span class="pille tre-av-tre">3 av 3</span>' in rader[0]

    @pytest.mark.parametrize("versjon,adresse,id_", STYRKEVINDUENE)
    def test_setningene_fra_del_2(self, request, versjon, adresse, id_):
        """Ville feilet hvis første linje, utslaget med merkene eller linja om
        råd manglet, som med «Både +1 og -1 teller, så en sjekk med +1 og en
        med -1 gir 2.» og «Signalet er ikke en spådom og ikke et råd.» (AK24)."""
        vinduet = _vinduet(_side(request.getfixturevalue(versjon), adresse), id_)
        tekst = uten_merker(vinduet)
        assert "Signalstyrke: hvor mange av de 3 sjekkene som slo ut, fra 0 til 3." in tekst
        assert "Ring rundt tallet betyr 2 eller 3." in tekst
        assert "Signalet er ikke en spådom og ikke et råd om å kjøpe eller selge." in tekst
        m = _makroene()
        assert f"Både {_felt(m.verdibrikke('+1'))} og {_felt(m.verdibrikke('-1'))} teller som utslag." in vinduet

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_streken_bare_paa_oversikten(self, request, versjon):
        """Ville feilet hvis linja om «–» manglet på oversikten, eller sto på
        aksjesiden, der ukjent_aksje sier det samme (AK24, spørsmål 4)."""
        k = request.getfixturevalue(versjon)
        linja = "«–» i stedet for et tall: ingen vurdering den dagen, og teksten under sier hvorfor."
        assert linja in _vinduet(_side(k, "/"), "hjelp-signalstyrke")
        aksje = "/aksje/BRFE" if versjon == "klient" else "/aksje/EQNR"
        assert linja not in _vinduet(_side(k, aksje), "hjelp-styrke")

    def test_tallene_kommer_fra_parametrene(self):
        """Ville feilet hvis «2 eller 3» var skrevet inn: med terskelen 3 har
        2 av 3 ingen ring (AK24)."""
        tre = ht.hjelpetekster(Parametre(terskel=3))
        assert tre["utslag"].ren.endswith("Ring rundt tallet betyr 3.")
        assert tre["styrke_2"].ren == "2 av 3 to slo ut, uten ring"
        to = ht.hjelpetekster(STANDARD)
        assert to["styrke_2"].ren == "2 av 3 to slo ut: står under «Skilte seg ut»"
        assert [m.terskel for m in tre["styrke_2"].merker] == [3]

    def test_raaadet_staar_i_ikke_raad(self):
        """Ville feilet hvis setningen om råd ikke var ikke_raad, den eneste
        som kan si «kjøpe eller selge» (spørsmål 17)."""
        assert ht.hjelpetekster()["ikke_raad"].tekst == (
            "Signalet er ikke en spådom og ikke et råd om å kjøpe eller selge."
        )


def _felt(merke) -> str:
    return f'<span class="merkefelt">{merke}</span>'


# --- AK25: samme form for Retning, børsometeret og de tre sjekkene ----------


class TestSammeForm:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_retningen_paa_oversikten(self, request, versjon):
        """Ville feilet hvis retningen sto som «↑ Positiv:» i fet tekst og ikke
        som en rad med pillen fra retningspille() (AK25)."""
        m = _makroene()
        vinduet = _vinduet(_side(request.getfixturevalue(versjon), "/"), "hjelp-retning")
        for retning in (POSITIV, NEGATIV, BLANDET, INGEN):
            assert f'<p class="merkerad">{_felt(m.retningspille(RETNINGSVISNING[retning]))} ' in vinduet, retning
        assert f'<p class="merkerad">{_felt(m.retningspille(UKJENT_RETNING))} ' in vinduet
        assert "<strong>↑ Positiv:</strong>" not in vinduet

    @pytest.mark.parametrize("versjon,adresse", [("klient", "/aksje/BRFE"), ("ekte", "/aksje/EQNR")])
    def test_retningen_og_sjekkene_paa_aksjesiden(self, request, versjon, adresse):
        """Ville feilet hvis retningen eller en sjekk på aksjesiden sto som
        tekst, som «Over gir +1, under gir -1», og ikke som rader med T +1,
        T 0 og T -1 fra brikker() (AK25)."""
        m = _makroene()
        side = _side(request.getfixturevalue(versjon), adresse)
        retning = _vinduet(side, "hjelp-retning-aksje")
        for r in (POSITIV, NEGATIV, BLANDET, INGEN):
            assert f'<p class="merkerad">{_felt(m.retningspille(RETNINGSVISNING[r]))} ' in retning, r
        for bokstav, felt in SJEKKBOKSTAVER:
            vinduet = _vinduet(side, f"hjelp-{felt}")
            for verdi in ("+1", "0", "-1"):
                assert f'<p class="merkerad">{_felt(m.brikker([(bokstav, felt, verdi)]))} ' in vinduet, (felt, verdi)

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_boersometeret(self, request, versjon):
        """Ville feilet hvis rammene sto som tekst, «Gul ramme er 3 av 3 og
        mørk 2 av 3», og ikke som rader med ruta og styrken (AK25)."""
        m = _makroene()
        vinduet = _vinduet(_side(request.getfixturevalue(versjon), "/boersometer"), "hjelp-boersometer")
        for klasse, styrke in (("ramme-gul", 3), ("ramme-moerk", 2)):
            rad = f'<p class="merkerad">{_felt(m.rammeproeve(klasse))} {_felt(m.styrke(styrke, 3, 2))}'
            assert rad in vinduet, klasse
        assert f'<p class="merkerad">{_felt(m.rammeproeve("uten-ramme"))} ' in vinduet

    @pytest.mark.parametrize(
        "versjon,adresse", [("klient", "/aksje/BRFE"), ("ekte", "/aksje/EQNR"), ("klient", "/boersometer")]
    )
    def test_hoeyst_60_ord_uten_merkene(self, request, versjon, adresse):
        """Ville feilet hvis ordene i merkene ble talt, eller en rad gjorde et
        vindu lengre enn 60 ord (spørsmål 4). Grensen gjelder aksjesiden og
        Børsometer, som i 8.20a og 8.20b; oversikten har ingen."""
        side = _side(request.getfixturevalue(versjon), adresse)
        for id_ in re.findall(r'<div id="(hjelp-[a-z-]+)" class="hjelpevindu"', side):
            if id_ in {"hjelp-ki", "hjelp-flere", "hjelp-kallene"}:
                continue
            innhold = _vinduet(side, id_).split("</div>", 1)[1].split('<p class="vist">')[0]
            assert len(re.findall(r"\w+", uten_merker(innhold))) <= 60, (adresse, id_)


# --- AK26: merkene i tekstene -------------------------------------------------


RESULTAT_SOM_TEKST = (r"(?<![\w⟦])[+-]1\b", r"(?<![\w⟦])\d av \d\b")


class TestMerkeneITekstene:
    def test_ingen_hjelpetekst_har_et_resultat_som_ren_tekst(self):
        """Ville feilet hvis +1, -1 eller «N av 3» sto som ren tekst i en
        hjelpetekst, som i trend fra før: «Over gir +1, under gir -1» (AK26)."""
        for p in (STANDARD, Parametre(terskel=3)):
            for noekkel, tekst in ht.hjelpetekster(p).items():
                uten = re.sub(r"⟦[^⟧]*⟧", "", f"{tekst.tittel} {tekst.tekst}")
                for moenster in RESULTAT_SOM_TEKST:
                    assert not re.search(moenster, uten), (noekkel, uten)

    def test_hvert_merke_kan_leses(self):
        """Ville feilet hvis en tekst hadde et merke malen ikke kjenner."""
        for noekkel, tekst in ht.hjelpetekster().items():
            for merke in tekst.merker:
                assert merke.slag in {"verdi", "brikke", "styrke", "retning", "ramme"}, (noekkel, merke)

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_slik_leser_du_signalet(self, request, versjon):
        """Ville feilet hvis boksen på oversikten hadde «hver gir +1, 0 eller
        -1.» som tekst, og ikke merkene fra makroene (AK26, spørsmål 20)."""
        m = _makroene()
        side = _side(request.getfixturevalue(versjon), "/")
        boksen = side.split('<section class="slik-leser"', 1)[1].split("</section>", 1)[0]
        assert f"hver gir {m.verdibrikke('+1')}, {m.verdibrikke('0')} eller {m.verdibrikke('-1')}." in boksen
        assert f"Både {m.verdibrikke('+1')} og {m.verdibrikke('-1')} teller som utslag." in boksen
        assert f"fra {m.styrke(0, 3, 2)} til {m.styrke(3, 3, 2)}." in boksen
        assert f"Om sjekkene som slo ut, ga {m.verdibrikke('+1')} eller {m.verdibrikke('-1')}." in boksen
        assert str(m.retningspille(RETNINGSVISNING[BLANDET])) in boksen
        tekst = re.sub(r"<[^>]+>", " ", boksen)
        assert not re.search(r"(?<!\w)[+-]1 (eller|og)", re.sub(r"<span class=\"brikke[^>]*>[^<]*</span>", "", boksen))
        assert "−" not in tekst

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_slik_leser_du_boersometeret(self, request, versjon):
        """Ville feilet hvis rammen i boksen på Børsometer sa 2 av 3 og 3 av 3
        som tekst, og ikke med merkene fra styrke() (AK26)."""
        m = _makroene()
        side = _side(request.getfixturevalue(versjon), "/boersometer")
        rammen = side.split('class="symbolfelt rammefelt"', 1)[1].split("</li>", 1)[0]
        assert f"mørk ved {m.styrke(2, 3, 2)}" in rammen
        assert f"gul ved {m.styrke(3, 3, 2)}" in rammen

    def test_ingen_minus_u2212(self):
        """Ville feilet hvis U+2212 sto som minus i hjelpen eller malene, og
        ikke bindestrek som i tabellen (AK26, regel 21)."""
        from pathlib import Path

        rot = Path(__file__).resolve().parents[1]
        for sti in [rot / "src" / "hjelpetekster.py", *sorted((rot / "src" / "templates").glob("*.html"))]:
            assert "−" not in sti.read_text(encoding="utf-8"), sti.name


# Gjennomgangen av 8.38 (09.12–10.12), de lave funnene i PR 1, bygget etter den
# stående regelen 08.12 kl. 21:43.
def _stil() -> str:
    from pathlib import Path

    return (Path(__file__).resolve().parents[1] / "src" / "static" / "stil.css").read_text(encoding="utf-8")


class TestGjennomgangenPr1:
    def test_pillene_er_halvfete_overalt(self):
        """BL6: ville feilet med «3 av 3» og «2 av 3» i vanlig vekt i hjelpen
        og KI-oppsettet, mens «1 av 3» og «0 av 3» (styrketall) er halvfete."""
        regel = re.search(r"^\.pille \{([^}]*)\}", _stil(), re.M).group(1)
        assert "font-weight: 700" in regel, regel

    def test_uten_ramme_folger_boersometeret(self):
        """BL9: ville feilet med «Uten ramme» regnet av terskelen i den ene
        teksten og av ANTALL_SJEKKER - 1 i den andre."""
        import boersometer

        uten = [n for n in range(ANTALL + 1) if boersometer.ramme(n) is None]
        assert ht.UTEN_RAMME_MERKER == " eller ".join(f"⟦{n} av {ANTALL}⟧" for n in uten)
        tekster = ht.hjelpetekster()
        assert ht.UTEN_RAMME_MERKER in tekster["uten_ramme"].tekst
        assert ht.UTEN_RAMME_MERKER in tekster["ramme_uten"].tekst

    def test_kommentaren_om_ringen_viser_til_spoersmaal_18(self):
        """BL10 og AKF8: ville feilet med kommentaren som bare sier at 2 av 3
        er «uten ring», mens hjelpen sier «Ring rundt tallet betyr 2 eller 3»."""
        foer = _stil().split(".pille.to-av-tre {", 1)[0].rsplit("*/", 2)[-2]
        assert "spørsmål 18" in foer, foer
