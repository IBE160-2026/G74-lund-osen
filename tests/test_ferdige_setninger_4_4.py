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

import ki_dagen
from ki_dagen import (
    AV_BRANSJENE,
    kontroller_dagen,
    lag_dagsprompt,
    setning_om_mest_ned,
    setning_om_mest_opp,
    setning_om_uka,
    setning_om_vanlig,
)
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
# Gruppens svar 20.12 kl. 18:55 (a, dag-5): de ferdige setningene om dagen
# står i lista over formene i reglene, som «…» uten merkelapp. De får det
# samme navnet her som merkelappen de hadde i dag-4, så testene leser dem som
# før. Starten skiller dem.
_I_REGLENE = re.compile(r"^  - «([^‹»]+)»$")
# Rettet 2026-12-23 (story 4.5, dag-6): også setningene om hovedindeksen,
# «bedre enn indeksen» og dem som skilte seg ut står ferdige i reglene, så
# starten leses som et mønster. Var bare starten som tekst.
_DAGENS = (
    ("De siste fem børsdagene ", "Setningen om hovedindeksen de siste fem børsdagene"),
    ("Det var ", "Setningen om antallet mot vanlig"),
    ("I snitt steg ", "Setningen om bransjen som steg mest"),
    ("I snitt falt ", "Setningen om bransjen som falt mest"),
    ("Hovedindeksen ", "Setningen om hovedindeksen"),
    (r"\d+ av \d+ aksjer gjorde det bedre", "Setningen om bedre enn indeksen"),
    (r"(?:\d+|Ingen aksjer) skilte seg ut", "Setningen om dem som skilte seg ut"),
)


def ferdige(prompt: str) -> dict[str, str]:
    """De ferdige setningene, etter navnet foran dem: under opplysningene,
    og for dagen fra dag-5 i reglene."""
    regler, _, etter = prompt.partition("\nOpplysningene:\n")
    ut = {}
    for linje in regler.split("\n"):
        if treff := _I_REGLENE.match(linje):
            navn = next(n for start, n in _DAGENS if re.match(start, treff.group(1)))
            ut[navn] = treff.group(1)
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
    """De ferdige setningene fra dag-6, i rekkefølgen reglene gir: hovedindeksen,
    uka, «bedre enn indeksen» og dem som skilte seg ut fra setning_om_indeksen,
    setning_om_bedre og setning_om_skilte, og så linjene under opplysningene,
    ordrett.

    Rettet 2026-12-27 (story 8.56, TH1 i gjennomgangen av 4.5): før laget testen
    hovedindeksen og «bedre enn indeksen» med formene fra dag-5, og tok bare med
    «Ingen aksjer skilte seg ut.»."""
    linjer = ferdige(lag_dagsprompt(grunnlag))
    setninger = []
    if (indeksen := ki_dagen.setning_om_indeksen(grunnlag)) is not None:
        setninger.append(indeksen)
    if "Setningen om hovedindeksen de siste fem børsdagene" in linjer:
        setninger.append(linjer["Setningen om hovedindeksen de siste fem børsdagene"])
    if (bedre := ki_dagen.setning_om_bedre(grunnlag)) is not None:
        setninger.append(bedre)
    setninger.append(ki_dagen.setning_om_skilte(grunnlag))
    for navn in (
        "Setningen om antallet mot vanlig",
        "navnene",
        "Setningen om bransjen som steg mest",
        "Setningen om bransjen som falt mest",
    ):
        if navn in linjer:
            setninger.append(linjer[navn])
    return " ".join(setninger)


# --- Merkelappene: funn fra gruppens prøve 19.12 ----------------------------
#
# Gruppens svar 19.12 kl. 16:45 og 16:50 (2): reglene nevnte alle merkelappene,
# også når setningen ikke sto under opplysningene, og modellen kopierte dem
# inn i teksten og skrev om antallet mot vanlig uten feltet. Testene under
# feilet på grenen før rettingen (2a0b957a), unntatt dem som sier at
# kontrollen stopper en merkelapp: det gjorde den alt, og den skal ikke bli
# løsere.

MERKELAPPENE_DAGEN = (
    "Setningen om hovedindeksen de siste fem børsdagene",
    "Setningen om antallet mot vanlig",
    "Setningen om bransjen som steg mest",
    "Setningen om bransjen som falt mest",
)
MERKELAPPENE_AKSJEN = (
    "Setningen om grensene",
    "Ordlyden om hovedindeksen",
    "Setningen om de siste 20 børsdagene",
    "Setningen om de siste 5 børsdagene",
    "Setningen om den siste måneden",
)
DAGEN_MED_ALT = {
    **DAGEN,
    "skilte_seg_ut_navn": [
        {"navn": "Brattfjell Energi", "styrke": 3, "retning": "positiv"},
        {"navn": "Laksevik Sjømat", "styrke": 2, "retning": "negativ"},
    ],
    "skilte_seg_ut_andre": 2,
    "skilte_seg_ut_vanlig": 3,
    "skilte_seg_ut_mot_vanlig": "flere",
    "hovedindeksen_uka": "steg",
    "bransje_mest_opp": "Sjømat",
    "bransje_mest_ned": "Energi",
}
AKSJEN_MED_ALT = {
    **AKSJE,
    "merke": "Utenfor målingen",
    "siste_20_vurdert": 20,
    "siste_20_positiv": 12,
    "siste_20_ingen": 8,
    "siste_5_kunne_telles": 5,
    "siste_5_samme_vei": 3,
    "siste_måned_skift": 2,
}
KOLON = "Ta bare med setningen etter kolon, aldri merkelappen."


def uten(grunnlag: dict, *felter: str) -> dict:
    return {n: v for n, v in grunnlag.items() if n not in felter}


def reglene_i(prompt: str) -> str:
    """Delen av prompten over opplysningene."""
    return prompt.partition("\nOpplysningene:\n")[0]


class TestMerkelappeneDagen:
    def test_uten_antallet_mot_vanlig(self):
        """Ville feilet på grenen: reglene nevnte «Setningen om antallet mot
        vanlig:» og feltet, også uten feltet."""
        prompt = lag_dagsprompt(uten(DAGEN_MED_ALT, "skilte_seg_ut_vanlig", "skilte_seg_ut_mot_vanlig"))
        assert "antallet mot vanlig" not in prompt.lower()
        assert "skilte_seg_ut_vanlig" not in prompt and "skilte_seg_ut_mot_vanlig" not in prompt
        assert "20 børsdagene" not in prompt

    def test_uten_hovedindeksen_siste_uke(self):
        prompt = lag_dagsprompt(uten(DAGEN_MED_ALT, "hovedindeksen_uka"))
        assert "siste fem børsdagene" not in prompt
        assert "hovedindeksen_uka" not in prompt

    @pytest.mark.parametrize(
        "felt, ord_, det_andre",
        [
            ("bransje_mest_opp", "I snitt steg", "  - «I snitt falt "),
            ("bransje_mest_ned", "I snitt falt", "  - «I snitt steg "),
        ],
    )
    def test_uten_bransjen_mest_opp_eller_ned(self, felt, ord_, det_andre):
        """Rettet 2026-12-20 (dag-5, gruppens svar kl. 18:55, a): den andre
        setningen står ferdig i reglene, ikke under opplysningene etter en
        merkelapp. Var «bransjen som … mest» i begge delene."""
        prompt = lag_dagsprompt(uten(DAGEN_MED_ALT, felt))
        assert ord_ not in prompt and felt not in prompt
        assert det_andre in reglene_i(prompt)

    def test_uten_bransjen_mest_opp_og_ned(self):
        prompt = lag_dagsprompt(uten(DAGEN_MED_ALT, "bransje_mest_opp", "bransje_mest_ned"))
        for ord_ in ("bransjen som steg mest", "bransjen som falt mest", "bransje_mest_opp", "bransje_mest_ned"):
            assert ord_ not in prompt, ord_

    def test_uten_navnene(self):
        prompt = lag_dagsprompt(uten(DAGEN_MED_ALT, "skilte_seg_ut_navn", "skilte_seg_ut_andre"))
        assert "formen for navnene" not in prompt.lower()
        assert "Blant dem var" not in prompt
        assert "skilte_seg_ut_navn" not in prompt and "skilte_seg_ut_andre" not in prompt

    def test_med_alt_staar_setningene_i_reglene_uten_merkelapp(self):
        """Gruppens svar 20.12 kl. 18:55 (a, dag-5): ville feilet på dag-4, der
        hver ferdig setning sto under opplysningene etter «Setningen om …:», og
        modellen kopierte merkelappene i prøve 2. Erstatter testen av at alle
        merkelappene og kolonregelen sto med alt."""
        g = DAGEN_MED_ALT
        prompt = lag_dagsprompt(g)
        assert "Setningen om" not in prompt and "merkelapp" not in prompt and KOLON not in prompt
        under = prompt.partition("\nOpplysningene:\n")[2]
        for setning in (setning_om_uka(g), setning_om_vanlig(g), setning_om_mest_opp(g), setning_om_mest_ned(g)):
            assert f"\n  - «{setning}»\n" in reglene_i(prompt), setning
            assert setning not in under, setning
        # Story 8.54 (TH4 i gjennomgangen av 4.4): «ordrett» sto også på dag-4,
        # i regelen om navnene. Var assert "ordrett" in reglene_i(prompt).
        # Rettet 2026-12-23 (story 4.5, gruppens svar kl. 13:48): uten
        # BRANSJEFORMEN har ingen form ‹ ›, og regelen sier bare at setningene er
        # ferdige. Var «Setningene uten ‹ › er ferdige».
        assert "Setningene er ferdige: dem skriver du ordrett" in reglene_i(prompt)

    def test_uten_feltene_bare_setningene_for_feltene_som_finnes(self):
        """Story 8.54 (BL3 i gjennomgangen av 4.4): uten feltene står ingen
        ferdig setning i lista over formene, og ingen merkelapp. Het
        test_uten_noen_merkelapp_ingen_kolonregel, fra dag-4, og var alltid
        sann.

        Rettet 2026-12-23 (story 4.5, dag-6): setningene om hovedindeksen,
        «bedre enn indeksen» og dem som skilte seg ut står ferdige når feltene
        finnes, og de finnes i DAGEN. Ingen av de fire setningene for feltene
        som mangler, står der. Var at ingen ferdig setning sto i lista.
        Rettet 2026-12-23 (AK6 i gjennomgangen, gruppens svar kl. 21:36): het
        test_uten_feltene_ingen_ferdig_setning_i_reglene."""
        import ki_dagen

        prompt = lag_dagsprompt(DAGEN)
        assert "Setningen om" not in prompt and "merkelapp" not in prompt
        linjene = [linje for linje in reglene_i(prompt).split("\n") if _I_REGLENE.match(linje)]
        assert linjene == [
            f"  - «{ki_dagen.setning_om_indeksen(DAGEN)}»",
            f"  - «{ki_dagen.setning_om_bedre(DAGEN)}»",
            f"  - «{ki_dagen.setning_om_skilte(DAGEN)}»",
        ], prompt

    @pytest.mark.parametrize("lapp", MERKELAPPENE_DAGEN)
    def test_en_tekst_med_merkelappen_stoppes(self, lapp):
        """Kontrollen blir ikke løsere: teksten som består, stoppes med
        merkelappen foran setningen, og grunnen sier at det er merkelappen."""
        linjer = ferdige(lag_dagsprompt(DAGEN_MED_ALT))
        tekst = tekst_fra_dagsprompten(DAGEN_MED_ALT)
        assert kontroller_dagen(tekst, DAGEN_MED_ALT).besto, kontroller_dagen(tekst, DAGEN_MED_ALT).grunn
        med = tekst.replace(linjer[lapp], f"{lapp}: {linjer[lapp]}")
        svar = kontroller_dagen(med, DAGEN_MED_ALT)
        assert not svar.besto
        assert any("merkelappen" in g for g in svar.grunner), svar.grunner

    def test_merkelappen_alene_stoppes(self):
        """Som i prøven: merkelappene uten setningene etter."""
        tekst = tekst_om_dagen(DAGEN) + " " + " ".join(f"{lapp}:" for lapp in MERKELAPPENE_DAGEN)
        svar = kontroller_dagen(tekst, DAGEN)
        assert not svar.besto
        assert sum("merkelappen" in g for g in svar.grunner) == len(MERKELAPPENE_DAGEN), svar.grunner


class TestMerkelappeneAksjen:
    @pytest.mark.parametrize(
        "felter, lapp, ord_",
        [
            (("merke",), "Setningen om grensene", ()),
            (("aksjen",), "Ordlyden om hovedindeksen", ()),
            (
                ("siste_20_vurdert", "siste_20_positiv", "siste_20_ingen"),
                "Setningen om de siste 20 børsdagene",
                ("siste_20_vurdert",),
            ),
            (("siste_5_kunne_telles", "siste_5_samme_vei"), "Setningen om de siste 5 børsdagene", ("siste_5_",)),
            (("siste_måned_skift",), "Setningen om den siste måneden", ("siste_måned_skift",)),
        ],
    )
    def test_uten_setningen_ingen_merkelapp(self, felter, lapp, ord_):
        """Ville feilet på grenen: regler() nevnte alle merkelappene."""
        prompt = lag_prompt(uten(AKSJEN_MED_ALT, *felter))
        assert lapp not in prompt
        for o in ord_:
            assert o not in prompt, o

    def test_med_alt_staar_alle_merkelappene_og_kolonregelen(self):
        prompt = lag_prompt(AKSJEN_MED_ALT)
        for lapp in MERKELAPPENE_AKSJEN:
            assert f"«{lapp}:»" in reglene_i(prompt), lapp
            assert f"\n{lapp}: " in prompt, lapp
        assert KOLON in reglene_i(prompt)

    def test_uten_noen_merkelapp_ingen_kolonregel(self):
        prompt = lag_prompt(uten(AKSJE, "aksjen"))
        assert "Setningen om" not in prompt and "Ordlyden om" not in prompt and "merkelapp" not in prompt

    def test_null_gir_ingen_merkelapp(self):
        """Tall som er 0, gir ingen setning, og da heller ingen merkelapp."""
        prompt = lag_prompt({**AKSJEN_MED_ALT, "siste_5_samme_vei": 0, "siste_måned_skift": 0})
        assert "Setningen om de siste 5 børsdagene" not in prompt
        assert "Setningen om den siste måneden" not in prompt

    @pytest.mark.parametrize("lapp", MERKELAPPENE_AKSJEN)
    def test_en_tekst_med_merkelappen_stoppes(self, lapp):
        """Kontrollen blir ikke løsere (den stoppet merkelappen alt)."""
        linjer = ferdige(lag_prompt(AKSJEN_MED_ALT))
        tekst = tekst_fra_aksjeprompten(AKSJEN_MED_ALT)
        assert kontroller(tekst, AKSJEN_MED_ALT).besto, kontroller(tekst, AKSJEN_MED_ALT).grunn
        assert not kontroller(tekst.replace(linjer[lapp], f"{lapp}: {linjer[lapp]}"), AKSJEN_MED_ALT).besto


class TestMerkelappeneEgenskapene:
    def test_dagene(self):
        """En ferdig setning står i reglene bare når feltet finnes, og et felt
        som kan mangle, nevnes bare når det finnes. Rettet 2026-12-20 (dag-5,
        gruppens svar kl. 18:55, a): ingen merkelapp og ingen kolonregel i
        prompten for dagen. Var at merkelappen sto i reglene bare når
        setningen sto under opplysningene."""
        r = random.Random(46)
        for _ in range(ANTALL):
            g = dagsgrunnlag(r)
            prompt = lag_dagsprompt(g)
            regler, _, under = prompt.partition("\nOpplysningene:\n")
            assert "Setningen om" not in prompt and KOLON not in prompt, g
            for lag, felt in (
                (setning_om_uka, "hovedindeksen_uka"),
                (setning_om_vanlig, "skilte_seg_ut_vanlig"),
                (setning_om_mest_opp, "bransje_mest_opp"),
                (setning_om_mest_ned, "bransje_mest_ned"),
            ):
                setning = lag(g)
                assert (setning is not None) == (felt in g), (felt, g)
                if setning:
                    assert f"\n  - «{setning}»\n" in regler, (felt, g)
            assert ("Formen for navnene" in under) == ("formen for navnene" in regler.lower()), g
            for felt in (
                "skilte_seg_ut_navn",
                "skilte_seg_ut_andre",
                "skilte_seg_ut_vanlig",
                "hovedindeksen_uka",
                "bransje_mest_opp",
                "bransje_mest_ned",
            ):
                if felt not in g:
                    assert felt not in prompt, (felt, g)

    def test_aksjene(self):
        r = random.Random(47)
        for _ in range(ANTALL):
            g = aksjegrunnlag(r)
            prompt = lag_prompt(g)
            regler, _, under = prompt.partition("\nOpplysningene:\n")
            for lapp in MERKELAPPENE_AKSJEN:
                assert (lapp in regler) == (f"\n{lapp}: " in under), (lapp, g)
            for felt, finnes in (
                ("siste_20_vurdert", "siste_20_vurdert" in g),
                ("siste_5_samme_vei", "siste_5_samme_vei" in g),
                ("siste_måned_skift", "siste_måned_skift" in g),
            ):
                if not finnes:
                    assert felt not in prompt, (felt, g)
            assert (KOLON in regler) == any(lapp in under for lapp in MERKELAPPENE_AKSJEN), g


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
