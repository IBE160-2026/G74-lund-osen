"""Story 4.4, del A: prompten gir setningene med tall ferdig under
opplysningene, bare når feltet finnes - gruppens svar 18.12 kl. 22:45,
FR-603, FR-605, spec-4-4-ferdige-setninger-naar-feltet-finnes.md.

Testene for hver form feiler på main (df7842b3): der viser prompten formen
med ‹ › også når feltet mangler, og skift-formen alltid med «ganger».
Egenskapstesten lager mange grunnlag med en random.Random med fast frø, uten
nye avhengigheter, og sjekker at en tekst laget av setningene i prompten og
reserveteksten (del B) består kontrollen, og at kontrollen ikke er blitt
løsere. Ingen nettkall (AD-8), ingen modell og ingen base.
"""

import random
import re

import pytest

from ki_dagen import AV_BRANSJENE, kontroller_dagen, lag_dagsprompt
from ki_eksempel import tekst_om_aksjen, tekst_om_dagen
from ki_formene import SJEKKENE, ordlyd_om_hovedindeksen, setning_om_retningen
from ki_kontroll import kontroller
from ki_prompt import lag_prompt

AKSJE = {
    "trend": 1,
    "bevegelse": 0,
    "interesse": -1,
    "styrke": 2,
    "retning": "Blandet",
    "aksjen": "steg",
    "hovedindeksen": "steg",
}
DAGEN = {
    "aksjer": 15,
    "ukedag": "tirsdag",
    "hovedindeksen": "falt",
    "bedre_enn_indeksen": 9,
    "med_kurs": 15,
    "skilte_seg_ut": 4,
    "skilte_seg_ut_positiv": 2,
    "skilte_seg_ut_negativ": 1,
    "skilte_seg_ut_blandet": 1,
}

_LINJE = re.compile(r"^(Setningen om [^:]+|Ordlyden om hovedindeksen): (.+)$")
_NAVNENE = re.compile(r"^Formen for navnene denne dagen er «(.+)»$")


def ferdige(prompt: str) -> dict[str, str]:
    """De ferdige setningene under opplysningene, etter navnet foran dem."""
    _, _, etter = prompt.partition("\nOpplysningene:\n")
    ut = {}
    for linje in etter.split("\n")[1:]:
        if treff := _LINJE.match(linje):
            ut[treff.group(1)] = treff.group(2)
        elif treff := _NAVNENE.match(linje):
            ut["navnene"] = treff.group(1)
    return ut


# --- For hver form: feiler på main -----------------------------------------


class TestSkift:
    def test_ett_skift_gir_1_gang_ferdig(self):
        """AK1: ville feilet hvis prompten viste formen med «ganger» fast."""
        prompt = lag_prompt({**AKSJE, "siste_måned_skift": 1})
        setning = "Den siste måneden skiftet retningen 1 gang."
        assert ferdige(prompt).get("Setningen om den siste måneden") == setning
        assert "‹siste_måned_skift›" not in prompt
        assert "1 ganger" not in prompt

    def test_minst_og_flere_skift(self):
        """AK1: «minst» med merket, og «ganger» for flere enn ett."""
        prompt = lag_prompt({**AKSJE, "siste_måned_skift": 1, "siste_måned_merke": "minst"})
        assert ferdige(prompt)["Setningen om den siste måneden"] == "Den siste måneden skiftet retningen minst 1 gang."
        prompt = lag_prompt({**AKSJE, "siste_måned_skift": 4})
        assert ferdige(prompt)["Setningen om den siste måneden"] == "Den siste måneden skiftet retningen 4 ganger."

    def test_uten_skift_ingen_form(self):
        """AK2: ville feilet hvis prompten viste formen for skift uten feltet."""
        prompt = lag_prompt(AKSJE)
        assert "skiftet retningen" not in prompt
        assert "Setningen om den siste måneden" not in ferdige(prompt)


class TestDeSiste5:
    def test_med_feltet_ferdig(self):
        prompt = lag_prompt({**AKSJE, "siste_5_kunne_telles": 4, "siste_5_samme_vei": 3})
        assert ferdige(prompt)["Setningen om de siste 5 børsdagene"] == (
            "Aksjen gikk samme vei som hovedindeksen 3 av de 4 dagene som kunne telles av de siste 5 børsdagene."
        )
        assert "‹siste_5" not in prompt

    def test_uten_feltet_ingen_form(self):
        """AK2: ville feilet hvis prompten viste formen med ‹ › uten feltet."""
        prompt = lag_prompt(AKSJE)
        assert "som kunne telles av de siste 5" not in prompt
        assert "Setningen om de siste 5 børsdagene" not in ferdige(prompt)


class TestDagen:
    @pytest.mark.parametrize(
        "felt, navn, setning",
        [
            (
                {"skilte_seg_ut_vanlig": 3, "skilte_seg_ut_mot_vanlig": "flere"},
                "Setningen om antallet mot vanlig",
                "Det var flere enn vanlig: snittet de siste 20 børsdagene er 3.",
            ),
            (
                {"hovedindeksen_uka": "falt"},
                "Setningen om hovedindeksen de siste fem børsdagene",
                "De siste fem børsdagene falt hovedindeksen.",
            ),
            (
                {"hovedindeksen_uka": "uendret"},
                "Setningen om hovedindeksen de siste fem børsdagene",
                "De siste fem børsdagene var hovedindeksen uendret.",
            ),
            (
                {"bransje_mest_opp": "Sjømat"},
                "Setningen om bransjen som steg mest",
                f"I snitt steg sjømat mest {AV_BRANSJENE}.",
            ),
            (
                {"bransje_mest_ned": "Energi"},
                "Setningen om bransjen som falt mest",
                f"I snitt falt energi mest {AV_BRANSJENE}.",
            ),
        ],
    )
    def test_med_feltet_ferdig(self, felt, navn, setning):
        prompt = lag_dagsprompt({**DAGEN, **felt})
        assert ferdige(prompt)[navn] == setning
        assert "‹skilte_seg_ut_vanlig›" not in prompt and "‹bransje_mest" not in prompt

    def test_uten_feltene_ingen_form(self):
        """AK2: ville feilet hvis prompten viste formene for antallet mot
        vanlig, hovedindeksen siste uke og bransjen mest opp og ned uten
        feltene. Modellen skrev snittet med et oppdiktet tall."""
        prompt = lag_dagsprompt(DAGEN)
        assert "snittet de siste 20 børsdagene er" not in prompt
        assert "De siste fem børsdagene" not in prompt
        assert "I snitt steg" not in prompt and "I snitt falt" not in prompt
        assert "‹" + "skilte_seg_ut_vanlig" not in prompt


class TestKontrollenErIkkeLoesere:
    def test_1_ganger_stoppes(self):
        """AK3."""
        grunnlag = {**AKSJE, "siste_måned_skift": 1}
        tekst = tekst_om_aksjen(grunnlag, ordlyd_om_hovedindeksen(grunnlag))
        assert kontroller(tekst, grunnlag).besto
        assert not kontroller(tekst.replace("1 gang.", "1 ganger."), grunnlag).besto

    def test_snitt_uten_feltet_stoppes(self):
        """AK3."""
        tekst = tekst_om_dagen(DAGEN) + " Det var flere enn vanlig: snittet de siste 20 børsdagene er 4."
        assert not kontroller_dagen(tekst, DAGEN).besto


# --- Egenskapstesten --------------------------------------------------------

ANTALL = 2000
NAVN = ("Brattfjell Energi", "Kvitstein Mineral", "Laksevik Sjømat", "Trygghavn Forsikring", "Breivik Kraft", "Aker BP")
BRANSJER = ("Energi", "Sjømat", "Finans", "Industri", "Shipping")


def aksjegrunnlag(r: random.Random) -> dict:
    """Et grunnlag som ki_grunnlag kunne gitt, med skift 0, 1 og flere, med og
    uten «minst», og med mønstre, merket og dagen som mangler."""
    g = {navn: r.choice((-1, 0, 1)) for navn in ("trend", "bevegelse", "interesse")}
    tegn = {g[n] for n in ("trend", "bevegelse", "interesse") if g[n]}
    g["styrke"] = sum(1 for n in ("trend", "bevegelse", "interesse") if g[n])
    g["retning"] = "Ingen" if not tegn else "Positiv" if tegn == {1} else "Negativ" if tegn == {-1} else "Blandet"
    for felt in ("aksjen", "hovedindeksen"):
        if r.random() < 0.8:
            g[felt] = r.choice(("steg", "falt", "uendret"))
    if r.random() < 0.2:
        g["merke"] = "Utenfor målingen"
    if r.random() < 0.6:
        vurdert = r.randint(10, 20)
        kutt = sorted(r.randint(0, vurdert) for _ in range(3))
        antall = [kutt[0], kutt[1] - kutt[0], kutt[2] - kutt[1], vurdert - kutt[2]]
        g["siste_20_vurdert"] = vurdert
        for felt, n in zip(("siste_20_positiv", "siste_20_negativ", "siste_20_blandet", "siste_20_ingen"), antall):
            if n:
                g[felt] = n
    if r.random() < 0.6:
        telt = r.randint(3, 5)
        g["siste_5_kunne_telles"] = telt
        g["siste_5_samme_vei"] = r.randint(0, telt)
    if r.random() < 0.8:
        g["siste_måned_skift"] = r.choice((0, 1, 1, 1, 2, 3, 7, 22))
        if r.random() < 0.4:
            g["siste_måned_merke"] = "minst"
    return g


def dagsgrunnlag(r: random.Random) -> dict:
    """Et grunnlag for dagen med feltene som kan mangle, borte eller med."""
    pos, neg, bl = (r.randint(0, 3) for _ in range(3))
    g = {
        "aksjer": r.randint(3, 20),
        "ukedag": r.choice(("mandag", "tirsdag", "onsdag", "torsdag", "fredag")),
        "skilte_seg_ut": pos + neg + bl,
        "skilte_seg_ut_positiv": pos,
        "skilte_seg_ut_negativ": neg,
        "skilte_seg_ut_blandet": bl,
    }
    if r.random() < 0.8:
        g["hovedindeksen"] = r.choice(("steg", "falt", "uendret"))
    if r.random() < 0.8:
        g["med_kurs"] = r.randint(1, g["aksjer"])
        g["bedre_enn_indeksen"] = r.randint(0, g["med_kurs"])
    ut = g["skilte_seg_ut"]
    if ut and r.random() < 0.7:
        retninger = ["positiv"] * pos + ["negativ"] * neg + ["blandet"] * bl
        antall = min(ut, 5, len(NAVN))
        g["skilte_seg_ut_navn"] = [
            {"navn": navn, "styrke": r.choice((2, 3)), "retning": retning}
            for navn, retning in zip(r.sample(NAVN, antall), r.sample(retninger, antall))
        ]
        if ut > antall:
            g["skilte_seg_ut_andre"] = ut - antall
    if r.random() < 0.5:
        g["skilte_seg_ut_vanlig"] = r.randint(0, 10)
        g["skilte_seg_ut_mot_vanlig"] = r.choice(("flere", "færre", "like mange"))
    if r.random() < 0.5:
        g["hovedindeksen_uka"] = r.choice(("steg", "falt", "uendret"))
    if r.random() < 0.6:
        g["bransje_mest_opp"] = r.choice(BRANSJER)
    if r.random() < 0.6:
        g["bransje_mest_ned"] = r.choice(BRANSJER)
    return g


def tekst_fra_aksjeprompten(grunnlag: dict) -> str:
    """Formene for sjekkene og retningen etter grunnlaget, og så hver ferdig
    setning under opplysningene, ordrett, i rekkefølgen der."""
    setninger = [SJEKKENE[navn][grunnlag[navn]] for navn in ("trend", "bevegelse", "interesse")]
    setninger.append(setning_om_retningen(grunnlag))
    setninger += ferdige(lag_prompt(grunnlag)).values()
    return " ".join(setninger)


def tekst_fra_dagsprompten(grunnlag: dict) -> str:
    """Formene med ‹ › som står igjen, fylt inn fra grunnlaget, og de ferdige
    setningene under opplysningene, ordrett, i rekkefølgen reglene gir."""
    linjer = ferdige(lag_dagsprompt(grunnlag))
    setninger = []
    if "hovedindeksen" in grunnlag:
        i = grunnlag["hovedindeksen"]
        setninger.append(f"Hovedindeksen {'var uendret' if i == 'uendret' else i} {grunnlag['ukedag']}.")
    if "Setningen om hovedindeksen de siste fem børsdagene" in linjer:
        setninger.append(linjer["Setningen om hovedindeksen de siste fem børsdagene"])
    if "bedre_enn_indeksen" in grunnlag:
        setninger.append(
            f"{grunnlag['bedre_enn_indeksen']} av {grunnlag['med_kurs']} aksjer gjorde det bedre enn indeksen."
        )
    if not grunnlag["skilte_seg_ut"]:
        setninger.append("Ingen aksjer skilte seg ut.")
    for navn in (
        "Setningen om antallet mot vanlig",
        "navnene",
        "Setningen om bransjen som steg mest",
        "Setningen om bransjen som falt mest",
    ):
        if navn in linjer:
            setninger.append(linjer[navn])
    return " ".join(setninger)


class TestEgenskapene:
    def test_aksjene(self):
        """AK1-AK3, og reserveteksten (AK4): for hvert grunnlag består en
        tekst av setningene i prompten og reserveteksten, setningen for et
        felt står i prompten bare når feltet finnes, og «1 ganger» stoppes."""
        r = random.Random(44)
        for _ in range(ANTALL):
            g = aksjegrunnlag(r)
            prompt = lag_prompt(g)
            linjer = ferdige(prompt)
            assert ("Setningen om den siste måneden" in linjer) == bool(g.get("siste_måned_skift")), g
            assert ("Setningen om de siste 5 børsdagene" in linjer) == bool(g.get("siste_5_samme_vei")), g
            assert "‹" not in "".join(linjer.values()), g
            tekst = tekst_fra_aksjeprompten(g)
            assert kontroller(tekst, g).besto, (g, tekst, kontroller(tekst, g).grunn)
            reserve = tekst_om_aksjen(g, ordlyd_om_hovedindeksen(g))
            assert kontroller(reserve, g).besto, (g, reserve, kontroller(reserve, g).grunn)
            if "1 gang." in tekst:
                assert not kontroller(tekst.replace("1 gang.", "1 ganger."), g).besto, g

    def test_dagene(self):
        """AK2, AK3 og AK4 for dagen: tekster av setningene i prompten og
        reserveteksten består, og et snitt som ikke står i grunnlaget,
        stoppes."""
        r = random.Random(45)
        for _ in range(ANTALL):
            g = dagsgrunnlag(r)
            prompt = lag_dagsprompt(g)
            linjer = ferdige(prompt)
            assert ("Setningen om antallet mot vanlig" in linjer) == ("skilte_seg_ut_vanlig" in g), g
            assert ("Setningen om hovedindeksen de siste fem børsdagene" in linjer) == ("hovedindeksen_uka" in g), g
            assert ("Setningen om bransjen som steg mest" in linjer) == ("bransje_mest_opp" in g), g
            assert ("Setningen om bransjen som falt mest" in linjer) == ("bransje_mest_ned" in g), g
            tekst = tekst_fra_dagsprompten(g)
            assert kontroller_dagen(tekst, g).besto, (g, tekst, kontroller_dagen(tekst, g).grunn)
            reserve = tekst_om_dagen(g)
            assert kontroller_dagen(reserve, g).besto, (g, reserve, kontroller_dagen(reserve, g).grunn)
            if "skilte_seg_ut_vanlig" not in g:
                oppdiktet = reserve + " Det var flere enn vanlig: snittet de siste 20 børsdagene er 4."
                assert not kontroller_dagen(oppdiktet, g).besto, g
