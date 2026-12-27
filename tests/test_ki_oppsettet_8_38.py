"""Story 8.38: KI-oppsettet (AK33–AK38, del 3, spørsmål 9–12).

Testene er skrevet før rettingen og feilet mot koden fra før. Demoen og
den ekte versjonen lages fra testbaser under tmp_path (regel 22), og ingen
test gjør nettkall (AD-8). Ingen modell kjøres: tekstene er demoens, som er
lagret i repoet, og tekster laget i testen.
"""

import hashlib
import json
import re
from pathlib import Path

import pytest

import ki_dagen
import omvisning
from ki_oppsett import aksjens_oppsett, dagens_oppsett, min_liste_oppsett
from markedsoversikt import RETNINGSVISNING
from signalberegning import BLANDET, NEGATIV, POSITIV
from test_vis_meg_rundt_8_26 import _side, ekte, klient, mal  # noqa: F401

ROT = Path(__file__).resolve().parents[1]
DAGEN = json.loads((ROT / "src" / "demo_ki_dagen.json").read_text(encoding="utf-8"))["rad"]["tekst"]
AKSJENE = json.loads((ROT / "src" / "demo_ki_tekster.json").read_text(encoding="utf-8"))["radene"]


def _makroene():
    import app as app_modul

    with app_modul.app.app_context():
        return app_modul.app.jinja_env.get_template("_brikker.html").module


def _boksen(side: str) -> str:
    return side.split('id="boersdagen-kort-fortalt"', 1)[1].split("</section>", 1)[0]


def _ki(side: str) -> str:
    return side.split('id="ki-teksten"', 1)[1].split("</section>", 1)[0]


# --- AK33 og AK34: teksten om dagen -------------------------------------------


class TestDagen:
    def test_tre_deler(self):
        """Ville feilet hvis teksten om dagen ikke ble delt i «Børsen»,
        «Skilte seg ut» og «Bransjene» når formene holder (AK33)."""
        oppsett = dagens_oppsett(DAGEN)
        assert oppsett is not None
        assert [d.overskrift for d in oppsett.deler] == ["Børsen", "Skilte seg ut", "Bransjene"]
        boersen = [l.tekst for l in oppsett.deler[0].linjer]
        assert any("gjorde det bedre enn indeksen" in t for t in boersen)
        assert any(t.startswith("Hovedindeksen") for t in boersen)

    def test_aksjene_en_per_linje_med_merkene(self, request):
        """Ville feilet med «Blant dem var …» som én setning, uten merkene
        fra tabellen (AK34)."""
        m = _makroene()
        boksen = _boksen(_side(request.getfixturevalue("klient"), "/"))
        assert '<div class="ki-oppsett"><div class="ki-tekst">' in boksen
        for tekst in ("Børsen", "Skilte seg ut", "Bransjene"):
            assert f'<h3 class="ki-delnavn">{tekst}</h3>' in boksen
        aksjene = boksen.split('<ul class="ki-aksjene">', 1)[1].split("</ul>", 1)[0]
        # Svaret på S5: styrken har prikket strek, fordi kontrollen har sjekket den.
        assert (
            f'<li><span class="tall">{m.styrke(3, 3, 2)}</span> {m.retningspille(RETNINGSVISNING[NEGATIV])} '
            '<span class="ki-navn">Brattfjell Energi</span></li>'
        ) in aksjene
        assert f'<span class="tall">{m.styrke(2, 3, 2)}</span> {m.retningspille(RETNINGSVISNING[BLANDET])}' in aksjene
        assert aksjene.count("<li>") == 5
        assert '<li class="ki-andre">og <span class="tall">5</span> andre</li>' in aksjene

    def test_en_annen(self):
        """Ville feilet hvis «og 1 andre» sto som før (AK34)."""
        tekst = DAGEN.replace("og 5 andre.", "og 1 andre.")
        linja = next(l for d in dagens_oppsett(tekst).deler for l in d.linjer if l.aksjer)
        assert linja.andre == "1 annen"

    @pytest.mark.parametrize(
        "ekstra",
        [
            "Det er en god dag å kjøpe.",
            "Hovedindeksen steg kraftig fredag.",
            "Blant dem var Brattfjell Energi (3 av 3, negativ) og Kvitstein Mineral.",
        ],
    )
    def test_en_setning_utenfor_formene_gir_teksten_som_foer(self, ekstra):
        """Ville feilet hvis en tekst med en setning utenfor formene ble satt
        opp (AK37, spørsmål 10)."""
        assert dagens_oppsett(f"{DAGEN}\n{ekstra}") is None
        assert dagens_oppsett(None) is None

    def test_tallene_har_prikket_strek(self, request):
        """Ville feilet hvis tallene i oppsettet mistet prikket strek (AK37)."""
        boksen = _boksen(_side(request.getfixturevalue("klient"), "/"))
        oppsettet = boksen.split('<div class="ki-oppsett"><div class="ki-tekst">', 1)[1].split("</div>", 1)[0]
        assert '<span class="tall">10</span> av <span class="tall">18</span> aksjer' in oppsettet

    def test_ordene_er_de_samme(self):
        """Ville feilet hvis oppsettet endret ordene i teksten, utenom «1
        annen» og tegnene rundt lista (AK37)."""
        oppsett = dagens_oppsett(DAGEN)
        ord_i_oppsettet = []
        for d in oppsett.deler:
            for l in d.linjer:
                ord_i_oppsettet += re.findall(r"\w+", l.tekst)
                for a in l.aksjer:
                    ord_i_oppsettet += re.findall(r"\w+", f"{a.navn} {a.styrke} av 3 {a.retning.tekst.lower()}")
                if l.andre:
                    ord_i_oppsettet += ["og", *re.findall(r"\w+", l.andre)]
        assert ord_i_oppsettet == re.findall(r"\w+", DAGEN)


# --- AK35: linja om Min liste -------------------------------------------------


class TestMinListe:
    def test_samme_liste_med_merker(self):
        """Ville feilet uten lista med merker i linja appen skriver (AK35)."""
        # Rettet 2026-12-20 (story 8.53, gruppens svar kl. 21:23): setningen
        # først og lista etter kolon. Var «I Min liste skilte … seg ut.».
        linja = min_liste_oppsett(
            "Disse aksjene i Min liste skilte seg ut: Brattfjell Energi (3 av 3, negativ), "
            "Havrand Shipping (2 av 3, positiv) og 1 annen."
        )
        assert [(a.navn, a.styrke, a.retning.tekst) for a in linja.aksjer] == [
            ("Brattfjell Energi", 3, "Negativ"),
            ("Havrand Shipping", 2, "Positiv"),
        ]
        assert linja.andre == "1 annen"
        assert min_liste_oppsett("Ingen av aksjene i Min liste skilte seg ut.") is None

    def test_appen_skriver_en_annen(self):
        """Ville feilet med «1 andre» der appen skriver linja (AK35,
        dagsgrunnlag.py)."""
        from dagsgrunnlag import MEST_NAVN, min_liste_linje
        from kursdata import Aksje
        from vurderingsdata import Vurdering

        aksjer = tuple(Aksje(f"A{i}", f"A{i}.OL", f"Aksje {chr(65 + i)}", "Energi") for i in range(MEST_NAVN + 1))
        v = Vurdering(
            styrke=3,
            retning=POSITIV,
            trend=1,
            bevegelse=1,
            interesse=1,
            slutt=1.0,
            justert_slutt=1.0,
            trend_avvik=0.1,
            dagens_endring=0.1,
            standardavvik=0.01,
            volumforhold=2.0,
        )
        linja = min_liste_linje(aksjer, {a.symbol: v for a in aksjer}, {a.symbol for a in aksjer})
        # Rettet 2026-12-20 (story 8.53): ingen «seg ut» etter lista. Var «og 1 annen seg ut.».
        assert linja.endswith("og 1 annen.")

    def test_siden_har_linja_med_merkene(self, request):
        """Ville feilet hvis linja om Min liste forsvant fra siden, eller sto
        uten merkene i demoen, der fem aksjer er merket (AK35)."""
        boksen = _boksen(_side(request.getfixturevalue("klient"), "/"))
        assert "Skrevet av appen." in boksen
        linja = boksen.split('class="min-liste-linje"', 1)[1].split("Skrevet av appen.", 1)[0]
        assert '<ul class="ki-aksjene">' in linja or "Ingen av aksjene i Min liste skilte seg ut." in linja


# --- AK36: teksten om aksjen --------------------------------------------------


class TestAksjen:
    def test_alle_demotekstene_settes_opp(self):
        """Ville feilet hvis en av demotekstene, som alle følger formene,
        ikke ble satt opp (AK36)."""
        for rad in AKSJENE:
            assert aksjens_oppsett(rad["tekst"]) is not None, rad["symbol"]

    def test_delene_og_merkene(self):
        """Ville feilet uten «Om sjekkene» (8.42, var «Sjekkene») med T-, B- og I-merket, «Retningen» og
        «De siste 20 børsdagene» med merkene for retningene (AK36), og
        «Hovedindeksen» for resten (spørsmål 9)."""
        rad = next(r for r in AKSJENE if r["symbol"] == "BRFE")
        oppsett = aksjens_oppsett(rad["tekst"])
        # Story 8.42 (spørsmål 31, gruppens svar 11.12 kl. 20:20): «Om sjekkene».
        # Rettet 2026-12-21 (story 8.54, f, gruppens svar 20.12 kl. 21:57): setningen
        # om skiftene står i en egen del, «Den siste måneden», etter de siste 20
        # børsdagene. Var under «De siste 20 børsdagene».
        assert [d.overskrift for d in oppsett.deler] == [
            "Om sjekkene",
            "Retningen",
            "De siste 20 børsdagene",
            "Den siste måneden",
            "Hovedindeksen",
        ]
        sjekkene = oppsett.deler[0].linjer
        assert [l.brikke for l in sjekkene] == [
            ("T", "trend", "-1"),
            ("B", "bevegelse", "-1"),
            ("I", "interesse", "-1"),
        ]
        assert oppsett.deler[1].linjer[0].retning == RETNINGSVISNING[NEGATIV]
        retningene = next(l for l in oppsett.deler[2].linjer if l.retninger).retninger
        assert [(r.tekst, t) for r, t in retningene][0] == ("Positiv", "positivt 10")
        assert {r.tekst for r, _t in retningene} >= {"Positiv", "Negativ"}

    def test_merket_over_delene(self):
        """Ville feilet hvis setningen om merket sto i en del (spørsmål 9)."""
        rad = AKSJENE[0]
        tekst = "Grensene er ikke målt på denne aksjen.\n" + rad["tekst"]
        oppsett = aksjens_oppsett(tekst)
        assert oppsett.merket == "Grensene er ikke målt på denne aksjen."
        assert all("Grensene" not in l.tekst for d in oppsett.deler for l in d.linjer)

    def test_utenfor_formene_som_foer(self):
        """Ville feilet hvis en tekst med en setning utenfor formene ble satt
        opp (AK37)."""
        assert aksjens_oppsett(AKSJENE[0]["tekst"] + " Aksjen ser sterk ut.") is None

    @pytest.mark.parametrize("versjon,adresse", [("klient", "/aksje/BRFE")])
    def test_siden(self, request, versjon, adresse):
        """Ville feilet hvis aksjesiden viste teksten i én <p> når formene
        holder (AK36)."""
        m = _makroene()
        ki = _ki(_side(request.getfixturevalue(versjon), adresse))
        assert '<div class="ki-oppsett"><div class="ki-tekst">' in ki and '<p class="ki-tekst">' not in ki
        # Story 8.42 (spørsmål 31): overskriften heter «Om sjekkene».
        assert '<h3 class="ki-delnavn">Om sjekkene</h3>' in ki
        assert str(m.brikker([("T", "trend", "-1")])) in ki
        assert str(m.retningspille(RETNINGSVISNING[POSITIV])) in ki

    def test_den_ekte_uten_tekst_som_foer(self, request):
        """Ville feilet hvis den ekte versjonen uten KI-tekst fikk et tomt
        oppsett."""
        side = _side(request.getfixturevalue("ekte"), "/aksje/EQNR")
        assert '<div class="ki-oppsett"><div class="ki-tekst">' not in side


# --- AK37: prompten, formene og kontrollen er uendret ---------------------------

# sha256 av filene på 796daf9e, med linjeskift som \n.
# Rettet 2026-12-18 (story 4.4): ki_prompt.py, ki_dagen.py og REGLER_DAGEN er endret
# for versjon 8 og dag-4, og regnet ut på nytt. ki_formene.py, ki_kontroll.py og
# kontroller_dagen er uendret, så kontrollen er den samme (AK3 i 4.4).
# Rettet 2026-12-19 (gruppens prøve, svarene kl. 16:45 og 16:50 (2)): ki_prompt.py,
# ki_dagen.py og REGLER_DAGEN er endret for merkelappene og regnet ut på nytt.
# kontroller_dagen har fått en egen grunn for en merkelapp. Den stoppet
# merkelappen før også, så kontrollen er ikke løsere. ki_formene.py og
# ki_kontroll.py er uendret.
# Rettet 2026-12-20 (gruppens svar kl. 18:55, a og c): ki_dagen.py og REGLER_DAGEN
# er endret for dag-5, der de ferdige setningene står i reglene uten merkelapp,
# og regnet ut på nytt. kontroller_dagen er uendret (KONTROLLER_DAGEN), og
# merkelappene den stopper, er de samme (MERKELAPPENE i ki_dagen.py). Var
# b133d049... og db8548fa....
# Rettet 2026-12-21 (story 8.54, gruppens svar 20.12 kl. 21:57): ki_dagen.py er
# endret for BL2 (kommentarene uten æ, ø og å), ECH2 (reglene() tar ut linjene
# før setningene settes inn) og b (kontroller_dagen stopper «0 ‹retning›» med
# en egen grunn). REGLER_DAGEN og prompten er de samme (PROMPTENE i
# test_smaa_rettinger_8_54.py), og kontrollen er strammere, ikke løsere.
# Var 4e31d516... og 1783b1b4....
UENDRET = {
    "ki_prompt.py": "6db8a33cceea9d61c5e5ed1aadd4f81bf5e54465badfeb690c15428a8656e1dd",
    "ki_formene.py": "c1ada50d23c158b67ed0374855a37efe9bb09f3ae217ece1af3bc2c80e4e3a66",
    "ki_kontroll.py": "a7dab03de6d3a1db6d9ada9c78d9b507e2b698c6e6bfe0b48179ef262e6c330e",
    # Svaret på S15 (TH5, 10.12 kl. 00:05): hele fila, med formene på modulnivå,
    # BRANSJEFORMEN og setning_om_navnene, som kontrollen og prompten bruker.
    # Story 8.54 (BL2, ECH2 og b1, gruppens svar 20.12 kl. 21:57). Var 4e31d516….
    # Story 8.54 (BL3 i gjennomgangen av 8.54, gruppens svar 21.12 kl. 17:51). Var 14146acf….
    # Story 4.5 (dag-6, gruppens svar 23.12 kl. 13:10, 13:18 og 13:48): de nye
    # setningene og regelen om ‹ ›. Kontrollen er den samme (KONTROLLAVTRYKK).
    # Var 61151abf….
    # Rettet 2026-12-23 (AK6 i gjennomgangen av 4.5, gruppens svar kl. 21:36):
    # docstringene for setning_om_skilte og reglene. Var fef44700….
    "ki_dagen.py": "7af0f5f1f6bff44d1e8588a91a23bacdbc39d6d3cfb0c6640226373b97855424",
}
# Rettet 2026-12-23 (story 4.5): REGLER_DAGEN er endret for dag-6, med
# plassholderne {indeksen}, {bedre} og {skilte}. Var 9151449c….
REGLER_DAGEN = "13aa73fec5167871326d51ab061c9a20ddc1a4ee855d31ca604e2ad303dc6078"
# Rettet 2026-12-23 (story 4.5, AK23, gruppens svar kl. 13:18, spørsmål 3):
# KONTROLLER_DAGEN er tatt ut. Kontrollen for dagen låses av KONTROLLAVTRYKK i
# test_ki_dagen.py, per promptversjon. Var 70a66587....


class TestLikSomKontrollen:
    def test_slutten_og_normaliseringen(self):
        """Ville feilet hvis ki_oppsett.py sa noe annet enn ki_dagen.py og
        ki_kontroll.py, som webserveren ikke kan importere (AD-10)."""
        import ki_kontroll
        import ki_oppsett

        assert ki_oppsett.AV_BRANSJENE == ki_dagen.AV_BRANSJENE
        for tekst in ("A\u00adB\u200bC", "e\u0301", "Vanlig tekst."):
            assert ki_oppsett.normaliser(tekst) == ki_kontroll.normaliser(tekst)


class TestUendret:
    @pytest.mark.parametrize("fil", sorted(UENDRET))
    def test_filene(self, fil):
        """Ville feilet med en endring i prompten, formene eller kontrollen
        (AK37)."""
        tekst = (ROT / "src" / fil).read_text(encoding="utf-8")
        assert hashlib.sha256(tekst.encode("utf-8")).hexdigest() == UENDRET[fil]

    def test_dagen(self):
        """Ville feilet med en endring i REGLER_DAGEN eller kontroller_dagen
        (AK37). Rettet 2026-12-23 (story 4.5, AK23): kontrollen låses av
        KONTROLLAVTRYKK for promptversjonen, ikke av teksten i funksjonen."""
        from test_ki_dagen import KONTROLLAVTRYKK, SAMME_PYTHON, kontrollens_avtrykk

        assert hashlib.sha256(ki_dagen.REGLER_DAGEN.encode("utf-8")).hexdigest() == REGLER_DAGEN
        # Story 8.56 (TH5 i gjennomgangen av 4.5): avtrykket er regnet med
        # ast.unparse i Python 3.13, så resten sammenlignes bare med den.
        if not SAMME_PYTHON:
            return
        # Rettet 2026-12-23 (story 4.5, AK2 i gjennomgangen, gruppens svar kl.
        # 21:36): en melding i stedet for en KeyError.
        assert ki_dagen.DAGSPROMPTVERSJON in KONTROLLAVTRYKK, (
            f"{ki_dagen.DAGSPROMPTVERSJON} har ingen verdi i KONTROLLAVTRYKK i tests/test_ki_dagen.py (E3)."
        )
        assert kontrollens_avtrykk() == KONTROLLAVTRYKK[ki_dagen.DAGSPROMPTVERSJON], (
            "Kontrollen for dagen er endret uten ny DAGSPROMPTVERSJON (E3)."
        )


# --- AK38: omvisningen, steg 9 og 16 --------------------------------------------


class TestOmvisningen:
    def test_ringen_tar_med_oppsettet(self):
        """Ville feilet hvis ringen i steg 9 og 16 gikk rundt noe annet enn
        boksen med det nye oppsettet (AK38)."""
        stegene = {s["nr"]: s for s in omvisning.omvisningen(demo=True)}
        assert "#boersdagen-kort-fortalt .ki-oppsett" in stegene[9]["anker"]
        assert "#ki-teksten .ki-oppsett" in stegene[17]["anker"]

    def test_teksten_i_steg_9_staar(self):
        """Spørsmål 11: steg 9 beholder sin tekst."""
        html = next(s["html"] for s in omvisning.omvisningen(side="oversikt") if s["nr"] == 9)
        assert "Kort om dagen: børsen, aksjene som skilte seg ut, og bransjene." in html


# Gjennomgangen av 8.38 (09.12–10.12), de lave funnene i PR 3, bygget etter den
# stående regelen 08.12 kl. 21:43.
def _stil() -> str:
    return (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")


class TestGjennomgangenPr3:
    def test_overskriftene_har_eget_klassenavn(self):
        """BL7 og ECH3: ville feilet med <h3 class="ki-del">, som på
        aksjesiden også får streken og luften fra rammen rundt KI-teksten."""
        malen = (ROT / "src" / "templates" / "_ki_oppsett.html").read_text(encoding="utf-8")
        assert '<h3 class="ki-delnavn">' in malen and 'class="ki-del"' not in malen

    def test_overskriftene_paa_aksjesiden(self, klient):  # noqa: F811
        """BL7 og ECH3: på siden står overskriftene med det nye navnet."""
        ki = _ki(_side(klient, "/aksje/BRFE"))
        # Story 8.42 (spørsmål 31): overskriften heter «Om sjekkene».
        assert '<h3 class="ki-delnavn">Om sjekkene</h3>' in ki

    def test_oppsettet_har_skriften_til_ki_teksten(self):
        """BL7 og ECH4: ville feilet hvis bare <p class="ki-tekst"> fikk 17 px
        og fargen --tekst, så oppsettet sto i 16 px og blekk."""
        stil = _stil()
        for side in ("side-aksje) .ki ", "side-oversikt) .boersdagen "):
            regel = re.search(re.escape(side) + r"\.ki-tekst \{([^}]*)\}", stil)
            assert regel and "font-size: 17px" in regel.group(1) and "color: var(--tekst)" in regel.group(1), side
        assert re.search(r"side-aksje\) \.ki \.ki-tekst strong \{", stil)

    def test_et_oppsett_uten_deler_er_ingen_oppsett(self):
        """ECH5: ville feilet med en tom boks for en tekst med bare merket
        eller bare hvitt rom, i stedet for teksten som før."""
        from ki_formene import MERKE, les_setning

        merket = "Grensene er ikke målt på denne aksjen."
        assert les_setning(merket) is not None and les_setning(merket).navn == MERKE
        assert aksjens_oppsett(merket) is None
        assert aksjens_oppsett("   ") is None
        assert dagens_oppsett("   ") is None

    def test_annen_byttes_bare_til_slutt(self):
        """ECH6 (tilleggsmerknaden): ville feilet hvis «annen» inne i et navn
        ble byttet med «andre»."""
        # Rettet 2026-12-20 (story 8.53): den nye formen. Var «I Min liste skilte … og 1 annen seg ut.».
        linje = min_liste_oppsett(
            "Disse aksjene i Min liste skilte seg ut: Ny annen Kraft (3 av 3, positiv) og 1 annen."
        )
        assert linje is not None
        assert [a.navn for a in linje.aksjer] == ["Ny annen Kraft"] and linje.andre == "1 annen"

    def test_de_usynlige_tegnene_er_de_samme(self):
        """ECH7 og TH6: ville feilet hvis kopien i ki_oppsett.py manglet et av
        tegnene ki_kontroll.py tar bort."""
        import ki_kontroll
        import ki_oppsett
        import ki_visning

        assert ki_oppsett._USYNLIGE == ki_kontroll._USYNLIGE == ki_visning._USYNLIGE

    @pytest.mark.parametrize("antall", [1, 2, 5])
    @pytest.mark.parametrize("andre_", [0, 1, 4])
    def test_lista_leses_slik_ki_dagen_skriver_den(self, antall, andre_):
        """TH6 (og TH4 b): det setning_om_navnene i ki_dagen.py skriver, leses
        av kopien i ki_oppsett.py, med og uten «andre»."""
        from dagsgrunnlag import ANDRE, NAVNENE
        from ki_oppsett import les_aksjene

        navnene = [
            {"navn": f"Selskap {i} ASA", "styrke": 3 - i % 2, "retning": ("positiv", "negativ")[i % 2]}
            for i in range(antall)
        ]
        setning = ki_dagen.setning_om_navnene({NAVNENE: navnene, ANDRE: andre_})
        lest = les_aksjene(setning[len("Blant dem var ") : -1])
        assert lest is not None, setning
        aksjer, rest = lest
        assert [(a.navn, a.styrke) for a in aksjer] == [(n["navn"], n["styrke"]) for n in navnene]
        assert rest == (str(andre_) if andre_ else ""), setning


def test_oppsettet_er_med_i_avtrykket_for_oversikten():
    """TH15: ville feilet hvis en endring i ki_oppsett.py eller ki_formene.py,
    som bestemmer hvordan «Børsdagen kort fortalt» ser ut, ikke ga rød test
    for bildene av oversikten."""
    from test_docker import MALENE_BAK_BILDET

    assert "src/ki_oppsett.py" in MALENE_BAK_BILDET and "src/ki_formene.py" in MALENE_BAK_BILDET


# Gruppens svar 10.12 kl. 00:05 på S1–S16 (rådet anbefalte det), funnene i PR 3.
class TestSvarenePr3:
    def test_s4_linja_om_min_liste_har_streken(self):
        """S4 (ECH1): ville feilet hvis streken og luften over linja om Min
        liste bare gjaldt en <p>, så linja i oppsettet (en <div>) sto rett
        under modellinja uten skille."""
        regel = re.search(r"side-oversikt\) \.boersdagen \.min-liste-linje \{([^}]*)\}", _stil())
        assert (
            regel and "border-top: 1px solid var(--strek)" in regel.group(1) and "padding-top: 10px" in regel.group(1)
        )

    def test_s5_prikket_strek_bare_paa_det_som_er_sjekket(self, klient):  # noqa: F811
        """S5 (ECH2): ville feilet hvis styrken i «Blant dem var …» mistet den
        prikkede streken, eller «og N andre» i linja om Min liste, som appen
        skriver selv, fikk den."""
        malen = (ROT / "src" / "templates" / "_ki_oppsett.html").read_text(encoding="utf-8")
        assert '<span class="tall">{{ styrke(' in malen
        side = _side(klient, "/")
        blant = _boksen(side).split('<ul class="ki-aksjene">', 1)[1].split("</ul>", 1)[0]
        assert '<span class="tall"><span class="pille' in blant
        from flask import render_template_string

        import app as app_modul

        # Rettet 2026-12-20 (story 8.53, gjennomgangen, ECH1): formen appen skriver nå,
        # med setningen før lista og tom slutt. Var tekst="I Min liste skilte" og slutt=" seg ut.".
        from dagsgrunnlag import MIN_LISTE_FLERE
        from ki_oppsett import Linje, Punkt
        from signalberegning import STANDARD

        linje = Linje(
            tekst=MIN_LISTE_FLERE,
            aksjer=(Punkt("Selskap A", 3, RETNINGSVISNING[POSITIV]),),
            andre="2 andre",
            slutt="",
        )
        with app_modul.app.test_request_context("/"):
            html = render_template_string(
                '{% from "_ki_oppsett.html" import min_liste with context %}{{ min_liste(linje) }}',
                linje=linje,
                antall_sjekker=3,
                parametre=STANDARD,
            )
        assert 'class="tall"' not in html and "og 2 andre" in html

    def test_s14_hver_form_for_dagen_faar_oppsettet(self):
        """S14 (TH4 a): ville feilet hvis en av formene i REGLER_DAGEN ikke ble
        lest av dagens_oppsett, så teksten sto som før i den ekte versjonen."""
        from ki_oppsett import AV_BRANSJENE

        setningene = [
            "Hovedindeksen steg fredag.",
            "Hovedindeksen falt mandag.",
            "Hovedindeksen var uendret onsdag.",
            "De siste fem børsdagene steg hovedindeksen.",
            "De siste fem børsdagene falt hovedindeksen.",
            "De siste fem børsdagene var hovedindeksen uendret.",
            "9 av 15 aksjer gjorde det bedre enn indeksen.",
            "4 skilte seg ut: 2 med positiv retning, 1 negativ og 1 blandet.",
            "1 skilte seg ut: 1 med negativ retning.",
            "Ingen aksjer skilte seg ut.",
            "Det var flere enn vanlig: snittet de siste 20 børsdagene er 3.",
            "Det var færre enn vanlig: snittet de siste 20 børsdagene er 3.",
            "Det var like mange som vanlig: snittet de siste 20 børsdagene er 3.",
            f"I snitt steg energi mest {AV_BRANSJENE}.",
            f"I snitt falt sjømat mest {AV_BRANSJENE}.",
            "I energi steg 3 av 4 aksjer.",
            "Blant dem var Selskap A ASA (3 av 3, positiv) og 2 andre.",
        ]
        for setning in setningene:
            assert dagens_oppsett(setning) is not None, setning
        assert dagens_oppsett(" ".join(setningene)) is not None

    def test_s15_hele_ki_dagen_er_uendret(self):
        """S15 (TH5): ville feilet med en endring i formene på modulnivå i
        ki_dagen.py, som _F_ANDRE eller BRANSJEFORMEN, som kontrollen og
        prompten for dagen bruker."""
        assert "ki_dagen.py" in UENDRET


# Gruppens svar 10.12 kl. 11:40 på spørsmål 43–46 (rådet anbefalte det).
class TestSvaret10_12:
    def test_45_en_annen_bytter_bare_etter_lista(self):
        """Spørsmål 45 (ECH6): ville feilet uten filteret, eller hvis det
        byttet «andre» inne i et navn, i «og 11 andre» eller i «andres»."""
        from ki_oppsett import en_annen

        assert en_annen("Blant dem var A (3 av 3, positiv) og 1 andre.") == (
            "Blant dem var A (3 av 3, positiv) og 1 annen."
        )
        for uendret in (
            "Blant dem var A (3 av 3, positiv) og 11 andre.",
            "Blant dem var A (3 av 3, positiv) og 2 andre.",
            "Blant dem var Ny og 1 andre Kraft (3 av 3, positiv) og 2 andre.",
            "Blant dem var A (3 av 3, positiv) og 1 andres.",
        ):
            assert en_annen(uendret) == uendret
        assert en_annen(None) is None and en_annen("") == ""

    def test_45_teksten_som_faller_tilbake_sier_en_annen(self, request, monkeypatch):
        """Spørsmål 45 (ECH6): ville feilet med «og 1 andre» på oversikten når
        teksten om dagen står som før, her fordi et navn har punktum og
        mellomrom («Wilh. Wilhelmsen»)."""
        import dataclasses

        import app as app_modul

        tekst = DAGEN.replace("og 5 andre.", "og 1 andre.").replace("Brattfjell Energi", "Wilh. Wilhelmsen")
        assert "og 1 andre." in tekst and dagens_oppsett(tekst) is None
        bygg = app_modul.bygg_dagsvisning
        # Rettet 2026-12-18 (story 4.4): bygg_dagsvisning tar også reserveteksten.
        monkeypatch.setattr(
            app_modul,
            "bygg_dagsvisning",
            lambda rad, g, reserve=None: dataclasses.replace(bygg(rad, g, reserve), tekst=tekst),
        )
        boksen = _boksen(_side(request.getfixturevalue("klient"), "/"))
        assert '<p class="ki-tekst">' in boksen and '<div class="ki-oppsett">' not in boksen
        assert 'og <span class="tall">1</span> annen.' in boksen
        assert "andre." not in boksen
