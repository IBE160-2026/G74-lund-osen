"""Story 8.38: de små tekstene.

Spesifikasjonen er spec-8-38-de-smaa-tekstene.md, med gruppens svar 09.12
kl. 20:50. Testene er skrevet før rettingen og feilet mot koden fra før.
Demoen lages i en midlertidig mappe, og den ekte versjonen fra en testbase
under tmp_path (regel 22). Ingen nettkall (AD-8).

Del 1 av PR-ene er merkene i hjelpen (AK24–AK26).
"""

import re
from html.parser import HTMLParser
from pathlib import Path

import pytest

import app as app_modul
import hjelpetekster as ht
from markedsoversikt import RETNINGSVISNING, SJEKKBOKSTAVER, UKJENT_RETNING
from signalberegning import BLANDET, INGEN, NEGATIV, POSITIV, STANDARD, Parametre
from test_vis_meg_rundt_8_26 import _side, ekte, klient, mal  # noqa: F401

ANTALL = ht.ANTALL_SJEKKER
ROT = Path(__file__).resolve().parents[1]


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
        # Story 8.60 (E4, gruppens svar 28.12 kl. 19:24): ny tekst, med de samme merkene.
        assert f"Tykk, mørk ramme rundt ruta: {m.styrke(2, 3, 2)}." in rammen
        assert f"Tykk, gul ramme: {m.styrke(3, 3, 2)}." in rammen
        assert f"ved aksjene med {m.styrke(3, 3, 2)} siste børsdag." in rammen

    def test_ingen_minus_u2212(self):
        """Ville feilet hvis U+2212 sto som minus i hjelpen eller malene, og
        ikke bindestrek som i tabellen (AK26, regel 21)."""

        rot = ROT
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


# --- PR 4: tekstene (AK5–AK17, AK19, AK20, AK22, AK23, AK31, AK32, AK51–AK57) --


def _ekte_aksje():
    return "/aksje/EQNR"


def _maal_en(side: str, monkeypatch) -> None:
    """Gjennomgangen av 8.38 (TH8): én aksje som kan følges, får en måling av
    omsetningen i testbasen (regel 22). Har lista ingen aksjer, kommer en
    oppdiktet med, med bransjen fra ferdige_lister, som i
    test_omvisningen_8_37c_nettleser_svarene.py."""
    import sqlite3

    import ferdige_lister
    import lagring_sqlite

    treff = re.search(r'<tr class="foelgbar" data-kode="([^"]+)"', side)
    kode = treff.group(1).upper() if treff else "TESTA"
    tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
    try:
        if treff is None:
            tilkobling.execute("INSERT INTO boersliste (kode, navn) VALUES (?, ?)", (kode, "Testselskap A"))
            monkeypatch.setitem(ferdige_lister.BRANSJE, kode, "Energi")
        tilkobling.execute(
            "INSERT INTO omsetning (symbol, maalt, fra, til, handelsdager, dager_uten_volum, rader_uten_tall, "
            "median_omsetning, feil) VALUES (?, '2026-10-01', '2026-07-01', '2026-09-30', 63, 0, 0, 1000000.0, NULL)",
            (kode,),
        )
        tilkobling.commit()
    finally:
        tilkobling.close()


class TestFoelgSiden:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_linja_under_maalt_omsetning(self, request, versjon):
        """Ville feilet uten linja under «Målt omsetning» (AK7)."""
        side = _side(request.getfixturevalue(versjon), "/folg")
        feltet = side.split('<fieldset class="omsetningsfilter">', 1)[1].split("</fieldset>", 1)[0]
        assert (
            '<p class="omsetningslinje">Alle aksjene kan følges. Grensene i sjekkene er målt på aksjer som omsettes '
            # Story 8.43 (AK8, spørsmål 4): setningen om nivåene etter.
            "for over 32 MNOK om dagen. Aksjer under det får merket «Utenfor målingen». Nivåene under 32 MNOK "
            "sier bare hvor mye aksjen omsettes. Grensene i sjekkene er ikke prøvd ut på dem.</p>"
        ) in feltet.replace("&#171;", "«").replace("&#187;", "»")

    def test_32_fra_parametrene(self, monkeypatch):
        """Ville feilet med 32 skrevet inn i linja eller knappen (AK7, AK9)."""
        import ferdige_lister
        import valg

        monkeypatch.setattr(valg, "GRENSE_MNOK", 40.0)
        assert "over 40 MNOK om dagen" in valg.omsetningslinje()
        # Story 8.43: knappen «10–40 MNOK (kan følges)» følger grensen.
        assert ("mellom", "10–40 MNOK (kan følges)") in ferdige_lister.omsetningsfilter()

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_filterknappen_og_tallene(self, request, versjon):
        """Ville feilet med «Under 32 MNOK» uten «(kan følges)», eller
        knapper uten tall (AK9, AK10). Story 8.43: tre nivåer og «Ikke målt
        ennå», så fire tall."""
        side = _side(request.getfixturevalue(versjon), "/folg")
        feltet = side.split('<fieldset class="omsetningsfilter">', 1)[1].split("</fieldset>", 1)[0]
        assert "10–32 MNOK (kan følges)" in feltet and "Under 10 MNOK (kan følges)" in feltet
        tallene = re.findall(r'data-antall="(\d+)"', feltet)
        assert len(tallene) == 4
        n_rader = side.count('<tr class="foelgbar"')
        assert sum(map(int, tallene)) == n_rader

    def test_en_knapp_med_0_er_graa(self, request):
        """Ville feilet hvis en knapp med 0 kunne trykkes (AK10). Demoen
        har aksjer i alle tre gruppene, så testen ser på regelen i malen
        med 0 og på tallene."""
        side = _side(request.getfixturevalue("klient"), "/folg")
        feltet = side.split('<fieldset class="omsetningsfilter">', 1)[1].split("</fieldset>", 1)[0]
        for n, merke in re.findall(r'data-antall="(\d+)"><input([^>]*)>', feltet):
            assert ("disabled" in merke) == (n == "0")

    def test_tom_liste_sier_hvorfor(self, request):
        """Ville feilet hvis en tom liste etter en knapp med 0 ikke sa
        hvorfor (AK10), uten skript."""
        from collections import Counter

        import app as app_modul
        import ferdige_lister

        tom = app_modul._tom_grunn(ferdige_lister.IKKE_MAALT, Counter({"over": 3}))
        assert tom == "Alle aksjene er målt, så ingen står under «Ikke målt ennå»."
        assert app_modul._tom_grunn("", Counter()) == "Ingen aksjer passer med søket og filteret."
        side = _side(request.getfixturevalue("klient"), "/folg?q=finnesikke")
        ingen = side.split('id="ingen-treff"', 1)[1].split("</p>", 1)[0]
        assert "hidden" not in ingen.split(">", 1)[0]
        assert "Ingen aksjer passer med søket og filteret." in ingen
        assert 'data-grunn-ikke="Alle aksjene er målt' in ingen.replace("&#171;", "«")

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_vis_alle(self, request, versjon):
        """Ville feilet uten «Vis alle» ved en tom liste, med søket eller
        filtrene i lenken, eller med lenken inne i skjemaet, der skriptet tar
        den for «Alle» (AK11)."""
        side = _side(request.getfixturevalue(versjon), "/folg?q=finnesikke&omsetning=over&bransje=Energi&sorter=navn")
        skjema = side.split('<form class="folgfilter"', 1)[1].split("</form>", 1)[0]
        assert "vis-alle" not in skjema
        lenke = re.search(r'<a class="knapp vis-alle" href="([^"]+)">Vis alle</a>', side).group(1)
        assert "q=" not in lenke and "omsetning=" not in lenke and "bransje=" not in lenke
        assert "sorter=navn" in lenke and lenke.endswith("#filteret")

    def test_skriptet_setter_grunnen(self):
        """Ville feilet hvis skriptet ikke satte grunnen ved en tom liste
        (AK10)."""
        js = (ROT / "src" / "static" / "hjelp.js").read_text(encoding="utf-8")
        assert 'ingen.querySelector(".grunn")' in js and "ingen.dataset.ingen" in js

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_merket_forklart(self, request, versjon):
        """Ville feilet med merket uten forklaring, eller en forklaring bare i
        title, som ikke virker ved trykk (AK8, U141). Gjennomgangen av 8.38
        (TH8): grensen settes over alle aksjene, så de målte står under den i
        begge versjonene, og teksten er gruppens ordrett. Gruppens svar 10.12
        kl. 11:40 på spørsmål 46 (BL11) og kl. 15:36: teksten er gruppens
        ordrett."""
        import valg

        assert valg.UTENFOR_FORKLART == "Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer."
        monkeypatch = request.getfixturevalue("monkeypatch")
        monkeypatch.setattr(valg, "GRENSE_MNOK", 10**9)
        k = request.getfixturevalue(versjon)
        if 'class="utenformerke"' not in _side(k, "/folg"):
            # Den ekte testbasen har ingen måling for aksjene som kan følges, så
            # én får en måling under grensen.
            _maal_en(_side(k, "/folg"), monkeypatch)
        side = _side(k, "/folg")
        assert 'class="utenformerke"' in side
        assert re.search(r'<button type="button" class="utenformerke" popovertarget="utenfor-forklart"[^>]*>', side)
        assert f'<p id="utenfor-forklart-tekst">{valg.UTENFOR_FORKLART}</p>' in side
        assert 'aria-describedby="utenfor-forklart-tekst"' in side

    def test_s1_og_s2(self, request):
        """Ville feilet med «Appen følger alt» uten fra, eller «Dine egne
        aksjer» til oversikten fra Min liste (AK31, AK32)."""
        malen = (ROT / "src" / "templates" / "folg.html").read_text(encoding="utf-8")
        assert '<a href="{{ aksjelenke(valgt.kode) }}">{{ valgt.navn }}</a>' in malen
        assert '<p class="full-lenke"><a href="{{ tilbake_adresse }}">Dine egne aksjer</a></p>' in malen
        # Gjennomgangen av 8.38 (TH10): demoen har full liste, så lenken står;
        # fra Min liste og fra oversikten.
        for fra, start, slutt in (
            ("%2Fmin-liste%3Fvis%3Dalle", "/min-liste", "#din-egen-liste"),
            ("%2F", "/", "#dine-egne-aksjer"),
        ):
            side = request.getfixturevalue("klient").get(f"/folg?fra={fra}").data.decode("utf-8")
            assert 'class="full-lenke"' in side, fra
            lenke = side.split('class="full-lenke"><a href="', 1)[1].split('"', 1)[0]
            assert lenke.startswith(start) and lenke.endswith(slutt), lenke


class TestInnstillinger:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_spoersmaalstegn_og_innledningen(self, request, versjon):
        """Ville feilet uten «?» ved overskriften, uten innledningen, eller
        med linja nederst (AK14, spørsmål 6)."""
        side = _side(request.getfixturevalue(versjon), "/innstillinger")
        assert 'popovertarget="hjelp-innstillinger"' in side.split("</h1>", 1)[0]
        slutt = " til demoen startes på nytt." if versjon == "klient" else "."
        assert (
            "Her slår du av og på hjelpen, KI-teksten og notatene. Valgene gjelder alle sidene og huskes på denne "
            f"maskinen{slutt}"
        ) in side
        assert 'class="nederst"' not in side
        # Story 8.57 (C5, gruppens svar 28.12 kl. 12:22): ville feilet hvis den ekte
        # versjonen ikke nevnte kallene, eller demoen, som ikke viser dem, gjorde det.
        med_kallene = versjon == "ekte"
        assert ("Nederst står kallene til EODHD.</p>" in side) == med_kallene
        assert ('id="kallene"' in side) == med_kallene

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_de_tre_tekstene(self, request, versjon):
        """Ville feilet med tekstene fra før, eller «hver tekst har også sin
        egen bryter», som ikke stemmer (AK15, spørsmål 5 og 7)."""
        side = _side(request.getfixturevalue(versjon), "/innstillinger").replace("&#171;", "«").replace("&#187;", "»")
        assert (
            "Spørsmålstegnene og knappen «Omvisning». Forklaringene er faste, skrevet og sjekket av oss, uten KI. "
            "Av skjuler dem."
        ) in side
        assert (
            "Korte tekster om dagen og om hver aksje, skrevet av en språkmodell ut fra appens tall og sjekket før de "
            "vises. Merket «Laget av KI». Av skjuler alle. Bryteren ved hver tekst er det samme valget."
        ) in side
        assert (
            "Dine egne notater om aksjene, ett kort per aksje, med signalet den dagen og hva som skjedde etterpå. "
            "Samlet i «Mine notater». Appen sier aldri om noe var riktig. Av skjuler notatene, men sletter ingenting."
        ) in side
        assert "sin egen bryter" not in side

    def test_paastandene_stemmer(self, request):
        """Ville feilet hvis Hjelp av ikke fjernet «?» og «Omvisning» (AK15).
        Gjennomgangen av 8.38 (TH17): at bryteren ved en KI-tekst er det samme
        valget, prøves i test_innstillinger_ki.py, og at Notater av sletter
        ingenting, i test_notater.py."""
        k = request.getfixturevalue("klient")
        k.post("/innstillinger", data={"navn": "vis_hjelp", "til": "av"})
        side = _side(k, "/")
        assert 'class="hjelpeknapp"' not in side and 'id="omvisning"' not in side


class TestStripaOgOppdatert:
    def test_demostripa(self, request):
        """Ville feilet med «Eksempeltall» eller teksten fra før (AK16,
        spørsmål 15)."""
        side = _side(request.getfixturevalue("klient"), "/")
        stripa = side.split('<p class="eksempeltall">', 1)[1].split("</p>", 1)[0]
        tekst = re.sub(r"<[^>]+>", "", stripa)
        assert tekst.startswith(
            "Demoversjon: oppdiktede selskaper og kurser. Ekte kurser trenger en gratis nøkkel fra EODHD: "
            "Den ekte versjonen ↗"
        )
        assert "Eksempeltall" not in stripa
        assert 'target="_blank"' in stripa

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    @pytest.mark.parametrize("adresse", ["/", "/min-liste", "/boersometer", "/aksje/BRFE", "/folg", "/innstillinger"])
    def test_oppdatert_paa_alle_seks(self, request, versjon, adresse):
        """Ville feilet hvis en av de seks sidene manglet «?» ved «Oppdatert»,
        eller vinduet var et annet (AK17, AK23)."""
        if versjon == "ekte" and adresse == "/aksje/BRFE":
            adresse = _ekte_aksje()
        side = _side(request.getfixturevalue(versjon), adresse)
        linja = side.split('<div class="rad oppdatert">', 1)[1].split("</div>", 1)[0]
        assert 'popovertarget="hjelp-hentet"' in linja
        vinduet = _vinduet(side, "hjelp-hentet")
        avsnitt = re.findall(r"<p[^>]*>(.*?)</p>", vinduet.split("</h2>", 1)[1], flags=re.S)
        assert len(avsnitt) == 3
        tekst = uten_merker(vinduet)
        assert "Oppdatert: når kursene sist ble hentet, i norsk tid." in tekst
        # Rettet 2026-12-23 (story 2.28 del 2, gruppens svar kl. 23:52): her sluttet setningen med «en børsdag.».
        # Rettet 2026-12-26 (story 2.28 del 2, gjennomgangen BL3, svaret 24.12 kl. 23:20).
        assert (
            "Neste henting: tidligst kl. 22 en børsdag, eller før når forrige børsdag mangler og kallene rekker."
            in tekst
        )
        assert "Ingen kurser ennå: appen har ikke fått kurser for aksjen." in tekst
        assert "kveldsjobben kjører" in tekst and "Øverst står det eldste" not in tekst

    def test_neste_henting_fra_tidsgrensen(self, monkeypatch):
        """Ville feilet med «kl. 22» skrevet inn (AK55)."""
        from datetime import time

        import boersdag

        monkeypatch.setattr(boersdag, "TIDSGRENSE", time(21, 30))
        # Rettet 2026-12-23 (story 2.28 del 2, gruppens svar kl. 23:52): var «en børsdag.».
        assert ht.hjelpetekster()["neste_henting"].tekst.startswith("tidligst kl. 21.30 en børsdag, ")


class TestOversikten:
    def test_den_gule_boksen(self):
        """Ville feilet med «Eksempeltall:» i boksen eller ulik tekst i de to
        versjonene (AK20). Leser malen; den ferdige teksten med en ventende
        endring prøves i test_funnene_8_23.py (demoen) og
        test_vis_meg_rundt_8_26.py (den ekte), gjennomgangen av 8.38 (TH9)."""
        malen = (ROT / "src" / "templates" / "index.html").read_text(encoding="utf-8")
        boksen = malen.split('<p class="venter-melding" role="status">', 1)[1].split("</p>", 1)[0]
        assert "Eksempeltall" not in boksen
        # Rettet 2026-12-21 (story 8.54, e, gruppens svar 20.12 kl. 21:57): dagen fra
        # oensket_hentes(). Var «… hentingen etter {{ tidsgrense() }}.».
        assert "i lista venter på hentingen {{ oensket_hentes() }}." in boksen
        assert boksen.endswith("{% if eksempeltall %} (Demoen henter ikke.){% endif %}")

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_u134_rett_under_overskriften(self, request, versjon):
        """Ville feilet hvis setningen om hva appen gjør sto under linja med
        børsen og datoen (AK12)."""
        side = _side(request.getfixturevalue(versjon), "/")
        etter = side.split("</h1>", 1)[1]
        assert etter.lstrip().startswith('<p class="innledning hva-appen-gjoer">OSE Signal er et regelbasert signal')
        assert side.count("OSE Signal er et regelbasert signal") == 1

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_forklaringslinja(self, request, versjon):
        """Spørsmål 2: «Tabellen har …» som i dag; ville feilet med «Appen
        følger 16.» (AK19)."""
        side = _side(request.getfixturevalue(versjon), "/")
        assert "Appen følger 16." not in side


class TestAksjesiden:
    def test_venter_paa_henting(self):
        """Ville feilet med setningen fra før, eller «kl. 22» skrevet inn
        (AK5, spørsmål 25)."""
        malen = (ROT / "src" / "templates" / "aksje.html").read_text(encoding="utf-8")
        linja = malen.split('class="tidligere-dag venter-linje"', 1)[1].split("</p>", 1)[0]
        assert "følges på nytt. Kursene under er fra sist de ble hentet." in linja
        assert (
            "{% if eksempeltall %}(Demoen henter ikke.){% else %}Nye kommer ved neste henting, tidligst {{ oensket_hentes() }}."
            in linja
        )
        assert "kl. 22" not in linja

    @pytest.mark.parametrize("versjon", ["klient"])
    def test_u147_perioden_og_datoen_i_to_linjer(self, request, versjon):
        """Ville feilet hvis «6 mnd» og datoen sto i samme linje i
        overskriften over grafen (AK13). Gjennomgangen av 8.38 (TH10): i
        demoen; i den ekte versjonen har testbasen for kort kursserie til
        overskriften med datoen, og test_app.py
        prøver den der (test_velg_dag_uten_vurdering_viser_ikke_vurdert)."""
        k = request.getfixturevalue(versjon)
        adresse = "/aksje/BRFE" if versjon == "klient" else _ekte_aksje()
        # Gjennomgangen av 8.38 (TH10): datoen står med en valgt dag, og må stå,
        # ellers sjekker testen ingenting.
        dag = re.search(r'id="velg-dag"[^>]*max="(\d{4}-\d{2}-\d{2})"', _side(k, adresse)).group(1)
        side = _side(k, f"{adresse}?periode=velg&dag={dag}")
        assert 'class="grafdato"' in side
        assert re.search(r"fram til<span class=\"grafdato\"> \w+dag \d\d\.\d\d", side)


class TestHjelpen:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_lukkelinja(self, request, versjon):
        """Ville feilet med den gamle linja nederst i et vindu (AK22)."""
        side = _side(request.getfixturevalue(versjon), "/")
        linjene = re.findall(r'<p class="lukkes">(.*?)</p>', side)
        assert linjene and set(linjene) == {"Lukk: trykk på samme ? igjen, eller på «Lukk» eller Esc."}

    def test_boerslista(self):
        """Ville feilet med datoen skrevet inn (AK51, spørsmål 36).
        Story 8.46: fila er den nyeste under data/ (boerslista.listefil), i
        tmp_path i testene (tests/conftest.py), ikke en fast sti."""
        import json

        import boerslista
        import lagring_fil
        import omsetning

        # Gjennomgangen av 8.46, T7: en fil uten aksjer hoppes over, så
        # filene har én aksje hver.
        en_aksje = json.dumps([{"Code": "NYA", "Name": "Ny Aksje ASA", "Type": "Common Stock"}])
        data = lagring_fil.DATA_KATALOG
        (data / "proever").mkdir(parents=True)
        (data / "proever" / "symbolliste-OL-2026-10-22.json").write_text(en_aksje, encoding="utf-8")
        assert ht.hjelpetekster()["boerslista"].tekst.startswith("Lista over Oslo Børs er fra 22.10.2026.")
        # Svaret på S1: fila finnes i boerslista.py, og omsetning.py bruker den samme.
        assert omsetning.boerslista_dato is boerslista.boerslista_dato
        (data / "db" / "boerslista").mkdir(parents=True, exist_ok=True)
        (data / "db" / "boerslista" / "symbolliste-OL-2027-01-15.json").write_text(en_aksje, encoding="utf-8")
        assert "15.01.2027" in ht.hjelpetekster()["boerslista"].tekst

    def test_les_boerslista_bruker_samme_fil(self):
        """Ville feilet hvis --les-boerslista leste en annen fil enn den
        datoen leses av (AK51). Story 8.46: begge er den nyeste."""
        import json
        import sqlite3

        import fetch_prices
        import lagring_fil
        import lagring_sqlite

        data = lagring_fil.DATA_KATALOG
        for mappe, dato, kode in (("proever", "2026-10-22", "GML"), ("db/boerslista", "2027-01-15", "NYA")):
            (data / mappe).mkdir(parents=True, exist_ok=True)
            (data / mappe / f"symbolliste-OL-{dato}.json").write_text(
                json.dumps([{"Code": kode, "Name": f"{kode} ASA", "Type": "Common Stock"}]), encoding="utf-8"
            )
        fetch_prices.main(["--les-boerslista"])
        assert "15.01.2027" in ht.hjelpetekster()["boerslista"].tekst
        tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
        try:
            assert tilkobling.execute("SELECT kode FROM boersliste").fetchall() == [("NYA",)]
        finally:
            tilkobling.close()

    def test_boerslista_bare_i_den_ekte(self, request):
        """Ville feilet hvis datoen for Oslo Børs sto i demoen, som har
        oppdiktede selskaper (AK51). Gjennomgangen av 8.46, T14 (TH7): en
        lista er lagret først, så datoen ville stått, og teksten for en tom
        liste står heller ikke i demoen."""
        import json

        import boerslista
        import lagring_fil

        mappe = lagring_fil.DATA_KATALOG / "db" / "boerslista"
        mappe.mkdir(parents=True, exist_ok=True)
        (mappe / "symbolliste-OL-2026-10-22.json").write_text(
            json.dumps([{"Code": "NYA", "Name": "Ny Aksje ASA", "Type": "Common Stock"}]), encoding="utf-8"
        )
        assert boerslista.boerslista_dato() is not None
        side = _side(request.getfixturevalue("klient"), "/folg")
        assert "Lista over Oslo Børs er fra" not in side and boerslista.IKKE_HENTET not in side

    def test_datoen_regnes_bare_i_den_ekte(self, request, monkeypatch):
        """Gjennomgangen av 8.46, T10 (BL8): ville feilet hvis datoen for lista
        over Oslo Børs ble regnet (glob i data/) på hver side i demoen, der den
        ikke vises, eller ikke i den ekte versjonen, der den står bak «?»."""
        import boerslista

        kall = []
        den_ekte_listefil = boerslista.listefil

        def tell(*args, **kwargs):
            kall.append(1)
            return den_ekte_listefil(*args, **kwargs)

        monkeypatch.setattr(boerslista, "listefil", tell)
        demo = request.getfixturevalue("klient")
        for adresse in ("/", "/folg"):
            _side(demo, adresse)
        assert kall == []
        _side(request.getfixturevalue("ekte"), "/folg")
        assert kall

    def test_kallene(self, monkeypatch):
        """Ville feilet med «margin» (AK53, spørsmål 39)."""
        tekst = ht.hjelpetekster()["kallene_lista"].tekst
        assert "margin" not in tekst
        assert "Resten går først til et nytt forsøk hvis noe feiler, og så til å måle omsetningen" in tekst

    def test_foelg_en_aksje(self):
        """Ville feilet med «med en bransje som appen ikke følger» (AK54)."""
        assert "med en bransje som appen ikke følger" not in ht.hjelpetekster()["foelg_en_aksje"].tekst

    def test_ikke_maalt_likt_alle_fire_steder(self, request):
        """Ville feilet hvis hjelpen sa at en aksje som ikke er målt, merkes
        «Utenfor målingen» i lista, eller hvis siden for én aksje og steg 26
        sa noe annet (AK54, spørsmål 40)."""
        import omvisning

        t = ht.hjelpetekster()
        assert "eller ikke målt" not in t["foelg_en_aksje"].tekst
        assert t["ikke_maalt_folg"].tekst == "En aksje som ikke er målt ennå, merkes «Utenfor målingen» når den følges."
        malen = (ROT / "src" / "templates" / "folg.html").read_text(encoding="utf-8")
        assert "så den merkes «Utenfor målingen» når den følges, til omsetningen er målt." in malen
        assert '<span class="ikke-maalt">ikke målt ennå</span>' in malen
        steg = next(s["html"] for s in omvisning.omvisningen(side="folg") if s["nr"] == 29)
        # Gruppens svar 14.12 kl. 19:59: steg 29 sier det samme som de tre andre
        # stedene med én setning under merket, og testen sjekker den ordrett.
        assert "Kan følges, og merkes da «Utenfor målingen»." in steg.replace("&#171;", "«").replace("&#187;", "»")
        side = _side(request.getfixturevalue("klient"), "/folg")
        assert t["ikke_maalt_folg"].tekst in side.replace("&#171;", "«").replace("&#187;", "»")

    def test_oftere_positiv_er_ingen_spaadom(self):
        """Ville feilet med «Når kursene stiger, er retningen oftere positiv»
        eller «Positiv er vanligere enn negativ» som regel (AK57, spørsmål 42)."""
        assert ht.hjelpetekster()["oftere_positiv"].tekst == (
            "Positiv har vært vanligere enn negativ i perioder der kursene steg, fordi en trend kan vare i uker."
        )

    def test_samme_ord_om_endringen(self):
        """Ville feilet med «børsdagen før» i den ene og «forrige dag med
        kurs» i den andre (AK56, spørsmål 41)."""
        t = ht.hjelpetekster()
        assert "fra forrige dag med kurs" in t["endring"].tekst
        assert "fra forrige dag med kurs" in t["boersometer_endring"].tekst
        assert "børsdagen før" not in t["boersometer_endring"].tekst


# Gjennomgangen av 8.38 (09.12–10.12), de lave funnene i PR 4, bygget etter den
# stående regelen 08.12 kl. 21:43.
def _hjelp_md() -> str:
    return (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")


def _avsnittet(tekst: str, overskrift: str) -> str:
    return tekst.split(overskrift, 1)[1].split("\n### ", 1)[0]


class TestGjennomgangenPr4:
    def test_hjelp_md_om_vinduet_ved_oppdatert(self):
        """BL4: ville feilet med at «?» ved «Oppdatert» sier at aksjen er tatt
        inn, eller at «?» sier at appen slutter å følge den; vinduet sier bare
        hva «Ingen kurser ennå» betyr."""
        hjelp = _hjelp_md()
        assert "«?» ved «Oppdatert» og siden for aksjen sier" not in hjelp
        assert "«?» sier som før at appen slutter å følge den" not in hjelp
        assert "«?» ved «Oppdatert» sier kort hva «Ingen kurser ennå» betyr." in hjelp
        assert "appen slutter å følge den hvis det gjentar seg" in hjelp

    def test_raden_uten_kurser_har_lenken(self):
        """TH16 og AKF15: ville feilet uten at hjelpen sier at raden uten kurser
        har navnet som lenke til aksjesiden, som uten_data sa før (regel 13).
        Statusen under «Dine egne aksjer» står alt i hjelpen."""
        hjelp = _hjelp_md()
        assert "står nederst med «–», «ingen kurser ennå» og navnet som lenke til aksjesiden" in hjelp
        assert "«Tatt inn. Kursene kommer ved hentingen i morgen etter kl. 22.»" in hjelp

    def test_endringen_med_samme_ord_i_hjelp_md(self):
        """AKF14: ville feilet med «fra børsdagen før» om endringen i
        børsometeret, mens hjelpen i appen sier «fra forrige dag med kurs»
        (spørsmål 41)."""
        delen = _avsnittet(_hjelp_md(), "### Hva viser børsometeret?")
        assert "fra børsdagen før" not in delen and "endringen fra forrige dag med kurs" in delen

    def test_grensen_i_foelg_en_aksje_fra_parametrene(self, monkeypatch):
        """AKF11 og ECH14 (grensen): ville feilet med 32 skrevet inn i
        hjelpen på «Følg en aksje»."""
        import valg

        monkeypatch.setattr(valg, "GRENSE_MNOK", 40.0)
        assert "Under 40 MNOK om dagen merkes «Utenfor målingen»." in ht.hjelpetekster()["foelg_en_aksje"].tekst

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_signalet_viser_hvor(self, request, versjon):
        """ECH13: ville feilet med «Det viser hvor …», der «Det» ikke viser til
        noe etter at setningen om hva appen gjør, ble flyttet opp (U134)."""
        side = _side(request.getfixturevalue(versjon), "/")
        assert "Signalet viser hvor du kan se nærmere, ikke hva du bør kjøpe eller selge." in side
        assert "Det viser hvor du kan se nærmere" not in side

    def test_ak6_og_ak52_i_dokumentene(self):
        """TH14: dokumenttestene spesifikasjonen lover for AK6 og AK52."""
        spec = (ROT / "_bmad-output" / "implementation-artifacts").glob("spec-8-0-*.md")
        tekst = next(spec).read_text(encoding="utf-8")
        assert "*Endret 2026-12-09 (story 8.38, AK6, svar 3 07.12 kl. 16:14):*" in tekst
        prd = next((ROT / "_bmad-output" / "planning-artifacts" / "prds").glob("*/prd.md")).read_text(encoding="utf-8")
        assert "«Oppdatert …» i stripa bruker fortsatt det eldste tidspunktet blant aksjene." in prd
        ux = (ROT / "docs" / "ux-logg.md").read_text(encoding="utf-8")
        rad = next(linje for linje in ux.splitlines() if linje.startswith("| U156 |"))
        assert "Lista over Oslo Børs oppdateres ikke av seg selv" in rad and "AK51, AK52" in rad


# Gruppens svar 10.12 kl. 00:05 på S1–S16 (rådet anbefalte det), funnene i PR 4.
class TestSvarenePr4:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_s12_en_knapp_med_0_er_graa_og_har_grunnen(self, request, versjon, monkeypatch):
        """S12 (TH2): med grensen over alle aksjene har «Over …» ingen aksjer.
        Ville feilet hvis knappen med 0 kunne trykkes, ikke var grå, eller
        lista ikke sa hvorfor den er tom når knappen er valgt (AK10)."""
        import app as app_modul
        import valg

        monkeypatch.setattr(valg, "GRENSE_MNOK", 10**9)
        k = request.getfixturevalue(versjon)
        side = _side(k, "/folg")
        feltet = side.split('<fieldset class="omsetningsfilter">', 1)[1].split("</fieldset>", 1)[0]
        over = re.search(
            r'<label class="valgbrikke([^"]*)" data-antall="(\d+)"><input type="radio" name="omsetning" value="over"([^>]*)>',
            feltet,
        )
        assert over and over[2] == "0" and "tom" in over[1].split() and "disabled" in over[3], feltet
        valgt = _side(k, "/folg?omsetning=over")
        ingen = re.search(r'<p class="ingen" id="ingen-treff"([^>]*)><span class="grunn">([^<]*)</span>', valgt)
        assert ingen and "hidden" not in ingen[1], ingen
        assert ingen[2].replace("&#171;", "«").replace("&#187;", "»") == app_modul.tomme_grunner()["over"]


# --- PR 5: utseendet (AK1, AK18; resten i ..._nettleser.py) --------------------

STIL = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")


def _token(navn: str) -> str:
    return re.search(rf"--{navn}:\s*(#[0-9A-Fa-f]{{6}})", STIL).group(1)


def _luminans(hex_: str) -> float:
    def kanal(c):
        c = int(c, 16) / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (kanal(hex_[i : i + 2]) for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _kontrast(a: str, b: str) -> float:
    la, lb = sorted((_luminans(a), _luminans(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


class TestGulStrek:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_raden_heter_gul_strek(self, request, versjon):
        """Ville feilet med «Halvfet og strek» i boksen (AK1)."""
        side = _side(request.getfixturevalue(versjon), "/")
        assert "<strong>Gul strek</strong>" in side and "Halvfet og strek" not in side

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_boersometeret_sier_gul_strek(self, request, versjon):
        """Ville feilet med «halvfet skrift og strek» i «Slik leser du
        børsometeret» (AK1)."""
        side = _side(request.getfixturevalue(versjon), "/boersometer")
        rammen = side.split('class="symbolfelt rammefelt"', 1)[1].split("</li>", 1)[0]
        assert "med gul strek" in rammen and "halvfet" not in rammen

    def test_hjelpen_sier_ikke_halvfet_og_strek(self):
        """Ville feilet med «Halvfet og strek» eller oransje strek i
        docs/hjelp.md (AK1, spørsmål 21)."""
        hjelpen = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert "Halvfet og strek" not in hjelpen and "halvfet skrift og strek" not in hjelpen
        assert "oransje strek" not in hjelpen and "sterk oransje" not in hjelpen


class TestSpoersmaalstegnene:
    def test_kontrasten(self):
        """Ville feilet med ringen i --oransje på lys bakgrunn (1,64:1), eller
        et tegn under 4,5:1 (AK18, spørsmål 1)."""
        ring, fyll, blekk, gull = _token("gul-symbol"), _token("hjelp-bakgrunn"), _token("blekk"), _token("oransje")
        for bakgrunn in (_token("bakgrunn"), _token("kort"), fyll):
            assert _kontrast(ring, bakgrunn) >= 3, bakgrunn
        assert _kontrast(blekk, fyll) >= 4.5
        assert _kontrast(gull, blekk) >= 4.5

    def test_reglene(self):
        """Ville feilet med 44 px, radial-gradient i blekk, eller uten ring
        (AK18)."""
        regel = re.search(r"\nbutton\.hjelpeknapp \{([^}]*)\}", STIL).group(1)
        assert "width: 28px; height: 28px" in regel
        assert "border: 2px solid var(--gul-symbol)" in regel
        assert "background: var(--hjelp-bakgrunn)" in regel and "color: var(--blekk)" in regel
        moerk = re.search(
            r"header\.stripe button\.hjelpeknapp, \.tabellboks thead button\.hjelpeknapp \{([^}]*)\}", STIL
        ).group(1)
        assert (
            "color: var(--oransje)" in moerk
            and "border-color: var(--oransje)" in moerk
            and "background: var(--blekk)" in moerk
        )
        assert "@media" not in STIL.split("button.hjelpeknapp {", 1)[1].split("}", 1)[0]

    def test_omvisningen_tegner_dem_som_de_ser_ut(self):
        """Ville feilet med «?» i omvisningen som en vanlig knapp (AK18)."""
        regel = re.search(r"\n\.omvisning \.omvisning-sp \{([^}]*)\}", STIL).group(1)
        assert "border: 2px solid var(--gul-symbol)" in regel and "background: var(--hjelp-bakgrunn)" in regel


class TestGjennomgangenPr5:
    def test_omvisningen_tegner_spoersmaalstegnet_paa_28_px(self):
        """AKF12: ville feilet med «?» på 24 px i omvisningen, mens
        button.hjelpeknapp er 28 px (AK18: omvisningen tegner dem som de ser
        ut)."""
        stil = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
        # Regelen med målene; en tidligere regel for samme velger har bare kanten.
        sp = next(r for r in re.findall(r"\.omvisning \.omvisning-sp \{([^}]*)\}", stil) if "width" in r)
        knapp = re.search(r"^button\.hjelpeknapp \{([^}]*)\}", stil, re.M).group(1)
        assert "width: 28px; height: 28px" in sp and "width: 28px; height: 28px" in knapp, (sp, knapp)


# Gruppens svar 10.12 kl. 00:05 på S1–S16 (rådet anbefalte det), funnene i PR 5.
class TestSvarenePr5:
    def test_s3_hjelpen_sier_ikke_halvfet(self):
        """S3 (BL3): ville feilet med «halvfet» om radene som skilte seg ut i
        docs/hjelp.md, mot beskjeden 07.12 og AK1: alle selskapsnavnene er
        halvfete, så ordet skiller ikke radene."""
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert "halvfet" not in hjelp.lower()
        assert "sier hva den gule streken til venstre i en rad betyr" in hjelp

    def test_s2_merket_i_tabellen_i_boersometer(self, request, monkeypatch):
        """S2 (BL2, AKF2): ville feilet hvis «Utenfor målingen» ikke sto synlig
        i tabellen i Børsometer, der ruta ikke har plass (FR-412)."""
        import valg

        monkeypatch.setattr(valg, "GRENSE_MNOK", 10**9)
        side = _side(request.getfixturevalue("klient"), "/boersometer")
        tabellen = side.split('<table class="boersometertabell', 1)[1].split("</table>", 1)[0]
        assert re.search(r'<td class="selskap">(?:(?!</td>).)*<span class="utenformerke"', tabellen, re.S)

    def test_s2_klassene_for_plassen_under_endringen(self):
        """S2: ruta får klassen utenfor-N der merket har plass under endringen,
        regnet i boersometer.py som merket og grunnen."""
        import boersometer

        malen = (ROT / "src" / "templates" / "boersometer.html").read_text(encoding="utf-8")
        assert "{% for navn in kartrute.utenfor|sort %} utenfor-{{ navn }}{% endfor %}" in malen
        assert hasattr(boersometer, "utenforplass")


# Gruppens svar 10.12 kl. 11:40 på spørsmål 43–46 (rådet anbefalte det).
class TestSvaret10_12:
    def test_46_ikke_mindre_sikkert(self):
        """Spørsmål 46 (BL11): ville feilet med «så signalet er mindre
        sikkert», som kan leses som at signalet ellers er sikkert, i
        forklaringen ved merket eller i hjelpen som siterer den. Gruppens svar
        10.12 kl. 15:36: forklaringen er «Kan følges, men grensene i sjekkene er
        satt ut fra aksjer som handles mer.», og den eldre setningen står ikke
        igjen."""
        import valg

        assert valg.UTENFOR_FORKLART == "Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer."
        for fil in ("src/valg.py", "docs/hjelp.md"):
            tekst = (ROT / fil).read_text(encoding="utf-8")
            assert "mindre sikkert" not in tekst and "prøvd ut på så lite handel" not in tekst, fil
            assert "ikke målt på aksjer som omsettes så lite" not in tekst, fil
        hjelp = " ".join((ROT / "docs" / "hjelp.md").read_text(encoding="utf-8").split())
        assert f"viser «{valg.UTENFOR_FORKLART}»" in hjelp

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_43_ki_teksten_i_demoen(self, request, versjon):
        """Spørsmål 43 (AKF9): ville feilet hvis KI-teksten på Innstillinger i
        demoen ikke sa at noen tekster er skrevet for hånd, eller hvis den
        ekte versjonen sa det."""
        side = _side(request.getfixturevalue(versjon), "/innstillinger").replace("&#171;", "«").replace("&#187;", "»")
        tekst = (
            "Korte tekster om dagen og om hver aksje, skrevet av en språkmodell ut fra appens tall og sjekket før de "
            "vises. Merket «Laget av KI». Av skjuler alle. Bryteren ved hver tekst er det samme valget."
        )
        # Story 8.42 (spørsmål 43, AK17): i demoen setningen fra DEMO_FOR_HAAND.
        demo = " I demoen er noen av tekstene skrevet for hånd, og merket slik."
        if versjon == "klient":
            assert f"<p>{tekst}{demo}</p>" in side
        else:
            assert f"<p>{tekst}</p>" in side and "skrevet for hånd" not in side
        hjelp = " ".join((ROT / "docs" / "hjelp.md").read_text(encoding="utf-8").split())
        assert f"i demoen slutter teksten med «{demo.strip()}»" in hjelp


# Gruppens svar 10.12 kl. 13:15, PRD-sjekken punkt 3 (FR-411 og NFR-08).
class TestPrdSjekken:
    SIDENE = (
        "/",
        "/min-liste?vis=alle",
        "/boersometer",
        "/aksje/BRFE",
        "/investorside/BRFE",
        "/eodhd-demo",
        "/folg",
        "/innstillinger",
    )

    def test_punkt_3_demostripa_paa_hver_demoside(self, request):
        """Punkt 3: ville feilet hvis en side fra demobasen manglet demostripa,
        eller hvis stripa sa «Eksempeltall» (AK16)."""
        k = request.getfixturevalue("klient")
        for adresse in self.SIDENE:
            side = _side(k, adresse)
            stripa = side.split('<p class="eksempeltall">', 1)[1].split("</p>", 1)[0]
            assert stripa.startswith(app_modul.EKSEMPELTALL_MERKE), adresse
            assert "Eksempeltall" not in stripa, adresse

    def test_punkt_3_ekte_uten_stripa(self, request):
        """Punkt 3: ville feilet hvis en side fra den ekte basen hadde stripa."""
        side = _side(request.getfixturevalue("ekte"), "/")
        assert '<p class="eksempeltall">' not in side and app_modul.EKSEMPELTALL_MERKE not in side

    def test_punkt_3_prd_sier_det_appen_sier(self):
        """Punkt 3: ville feilet med «Eksempeltall» på hver demoside i FR-411 og
        NFR-08, som appen ikke lenger sier etter 8.38."""
        prd = (
            ROT / "_bmad-output" / "planning-artifacts" / "prds" / "prd-G74-lund-osen-2026-09-20" / "prd.md"
        ).read_text(encoding="utf-8")
        fr_411 = prd.split("#### FR-411", 1)[1].split("\n#### ", 1)[0]
        nfr_08 = prd.split("### NFR-08", 1)[1].split("\n### ", 1)[0]
        for krav in (fr_411, nfr_08):
            tekst = " ".join(krav.split())
            assert "Eksempeltall" not in tekst
            assert f"demostripa «{app_modul.EKSEMPELTALL_MERKE}»" in tekst
