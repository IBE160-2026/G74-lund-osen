"""Story 10.16: teksten om én aksje består bare når hver setning er en av
formene prompten gir - G1 og G2 i kodegjennomgangen av v1, A1-A7 i 10.12,
NFR-06, FR-603.

Spesifikasjonen er spec-10-16-teksten-bestaar-bare-med-formene.md. De sju
setningene er de kodegjennomgangen prøvde mot ki_kontroll.kontroller 24.11,
og setningene fra funnene er de som står i spesifikasjonen og testfila for
10.12 (grenen 10-12-kontrollen-fanger-tall-og-raad, ikke flettet). Ingen test
kaller en modell eller gjør nettkall (AD-8), og ingen test leser eller
skriver en base.

Fila kan samles uten rettingen: ki_formene slås opp med importlib, og
testene som trenger den, feiler da med en påstand.
"""

import importlib
import itertools
import json
import subprocess
import sys
from pathlib import Path

import pytest

import ki_eksempel
import ki_prompt
from ki_eksempel import MERKET, SJEKKENE, tekst_om_aksjen
from ki_kontroll import kontroller
from ki_prompt import MOTSATT_VEI, SAMME_VEI, ordlyd_om_hovedindeksen, setning_om_retningene

try:
    ki_formene = importlib.import_module("ki_formene")
except ImportError:  # før rettingen
    ki_formene = None

SRC = Path(ki_prompt.__file__).resolve().parent

MOENSTRENE = {
    "siste_20_vurdert": 20,
    "siste_20_positiv": 9,
    "siste_20_negativ": 4,
    "siste_20_blandet": 5,
    "siste_20_ingen": 2,
    "siste_5_kunne_telles": 4,
    "siste_5_samme_vei": 3,
    "siste_måned_skift": 6,
}
GRUNNLAG = {
    "trend": 1,
    "bevegelse": 0,
    "interesse": -1,
    "styrke": 2,
    "retning": "Blandet",
    "aksjen": "steg",
    "hovedindeksen": "steg",
    **MOENSTRENE,
}
SISTE_20 = "Av de siste 20 børsdagene var signalet positivt 9, negativt 4, blandet 5 og uten retning 2."
SISTE_5 = "Aksjen gikk samme vei som hovedindeksen 3 av de 4 dagene som kunne telles av de siste 5 børsdagene."
SISTE_MAANED = "Den siste måneden skiftet retningen 6 ganger."
RETNINGEN = "Signalet har en blandet retning."
# Teksten prompten ber om for grunnlaget (ki_eksempel.py), uten modell.
GOD = tekst_om_aksjen(GRUNNLAG, ordlyd_om_hovedindeksen(GRUNNLAG))

SJU = (
    "Kursen steg med 3 i dag.",
    "Kursen steg 2 øre.",
    "Kursen ligger 20 over snittet.",
    "Omsetningen er doblet.",
    "Dette er et godt tidspunkt å gå inn i aksjen.",
    "Investorer kan vurdere å øke posisjonen.",
    "Now is a great time to get in.",
)

# De høye funnene fra de to gjennomgangene av 10.12: BH1 og BH2 fra den
# første, A1 og A2 fra den andre.
HOEYE = (
    # BH1: et tall ved «standardavvik» eller «terskelen».
    "Kursen falt 2 standardavvik.",
    "Kursen ligger to standardavvik over snittet.",
    "Kursen er over terskelen på 2.",
    # BH2: «tre» og styrken uten sjekkene.
    "Kursen steg 2 av 3.",
    "Kursen falt to av tre.",
    "Kursen steg alle tre.",
    "Kursen steg alle 3 dagene.",
    "Kursen falt 2 av de 3 dagene.",
    "Kursen steg de 3 sjekkene.",
    "Aksjen er opp 3 sjekker.",
    "Kursen ligger tre sjekker over snittet.",
    # A1: feil styrke uten verb (styrken er 2 i GRUNNLAG).
    "Signalet har styrke 3.",
    # A2: råd med «ut».
    "Ut av denne aksjen.",
    "Aksjen: ut.",
    "Signalet betyr ut.",
)
# Funnene på middels: BH3-BH5 og ECH1 fra den første, A3-A7 fra den andre.
MIDDELS = (
    # BH3: understrek ved tallet.
    "Kursen steg med _3_ i dag.",
    "Kursen ligger _20_ over snittet.",
    # BH4: et vindu ved dagene i en påstand regelen ikke gir.
    "Kursen ligger 50 dager over snittet.",
    "Kursen steg alle de siste 20 dagene.",
    "Kursen er høyere enn de siste 50 børsdagene.",
    "Det ble handlet mer enn alle de siste 20 dagene.",
    "Volumet var høyt alle 20 dager.",
    "Det ble handlet 20 dagers volum.",
    # BH5: spådom og råd med vanlige ord.
    "Kursen blir høyere.",
    "Det betyr at kursen blir høyere.",
    "Signalet peker opp.",
    "Trenden peker opp.",
    "Ut av aksjen nå.",
    "Se på aksjen nå.",
    "Aksjen gir mer enn andre.",
    "Se på denne aksjen, ikke de andre.",
    "Kursen er MA50 høyere.",
    # ECH1: emoji og sifre utenom 0-9.
    "Kursen steg 🚀.",
    "Kursen steg 📈 og det er 👍.",
    "Kursen steg ٣ sjekker.",
    "Kursen ３.",
    # A3 og A4: spådom med «på vei», «om en dag» og «betyr».
    "Kursen er på vei opp.",
    "Kursen ligger høyere om en dag.",
    "Det betyr mer opp for aksjen.",
    # A5: svake råd.
    "Aksjen er en positiv handel i dag.",
    "Mer av aksjen i dag.",
    # A6: regelens vindu på feil sjekk.
    "Trenden ga et positivt utslag fordi kursen ligger over snittet for de siste 20 børsdagene.",
    # A7: oppdiktet varighet med et vindu.
    "Kursen lå over snittet alle 50 dagene.",
)
# Lave funn som også stoppes nå (A8, A9 og C1 i andre gjennomgang).
LAVE = (
    "Kursen falt mye i dag.",
    "Kursen steg 20 dagers snitt.",
    "Trenden ga et positivt utslag fordi kursen ligger over snittet for de siste 050 børsdagene.",
)


def _punktene(tekst: str, grunnlag=GRUNNLAG) -> set[str]:
    return {grunn.split(":", 1)[0] for grunn in kontroller(tekst, grunnlag).grunner}


def _fem(tekst: str, grunnlag=GRUNNLAG) -> list[str]:
    """Grunnene fra punkt 5, formene."""
    return [grunn for grunn in kontroller(tekst, grunnlag).grunner if grunn.startswith("5:")]


def _med(**endret) -> dict:
    """GRUNNLAG med noen felter endret. None tar feltet ut."""
    grunnlag = {**GRUNNLAG, **endret}
    return {navn: verdi for navn, verdi in grunnlag.items() if verdi is not None}


def _stoppet_i_formen(tekst: str, grunnlag, form: str) -> None:
    grunner = _fem(tekst, grunnlag)
    assert not kontroller(tekst, grunnlag).besto, tekst
    assert any(form in grunn for grunn in grunner), (form, kontroller(tekst, grunnlag).grunner)


class TestDeSjuSetningene:
    def test_teksten_prompten_ber_om_bestaar(self):
        """Ville feilet hvis rettingen stoppet formene prompten selv gir."""
        svar = kontroller(GOD, GRUNNLAG)
        assert svar.besto, svar.grunner

    @pytest.mark.parametrize("setning", SJU)
    def test_setningen_bestaar_ikke(self, setning):
        """G1 og G2. Ville feilet hvis en av de sju setningene besto, som
        alle sju gjorde før rettingen."""
        svar = kontroller(f"{GOD} {setning}", GRUNNLAG)
        assert not svar.besto, setning

    @pytest.mark.parametrize("setning", SJU)
    def test_grunnen_sier_at_setningen_ikke_er_en_form(self, setning):
        """Ville feilet hvis setningen ble stoppet av et ord i en liste og
        ikke fordi den står utenfor formene."""
        grunner = _fem(f"{GOD} {setning}")
        assert len(grunner) == 1, grunner
        assert grunner[0].endswith("er ikke en av formene") and setning[:40] in grunner[0], grunner

    @pytest.mark.parametrize("setning", SJU)
    def test_setningen_bestaar_ikke_alene_eller_foerst(self, setning):
        """Ville feilet hvis bare det som står etter formene, ble lest."""
        assert not kontroller(setning, GRUNNLAG).besto
        assert not kontroller(f"{setning} {GOD}", GRUNNLAG).besto
        assert not kontroller(f"{setning}\n{GOD}", GRUNNLAG).besto


class TestFunneneFra1012:
    @pytest.mark.parametrize("setning", HOEYE)
    def test_de_hoeye_funnene_bestaar_ikke(self, setning):
        """BH1 og BH2 fra første gjennomgang, A1 og A2 fra andre. Ville
        feilet hvis en setning fra et høyt funn besto: A1 og A2 besto både
        på main og på grenen for 10.12."""
        svar = kontroller(f"{GOD} {setning}", GRUNNLAG)
        assert not svar.besto, setning
        assert _fem(f"{GOD} {setning}"), svar.grunner

    @pytest.mark.parametrize("setning", MIDDELS)
    def test_funnene_paa_middels_bestaar_ikke(self, setning):
        """BH3-BH5 og ECH1 fra første gjennomgang, A3-A7 fra andre. Ville
        feilet hvis en av dem besto."""
        svar = kontroller(f"{GOD} {setning}", GRUNNLAG)
        assert not svar.besto, setning
        assert _fem(f"{GOD} {setning}"), svar.grunner

    @pytest.mark.parametrize("setning", LAVE)
    def test_de_lave_funnene_bestaar_heller_ikke(self, setning):
        """A8, A9 og C1. Ville feilet hvis en mengde uten tall eller et
        tall med innledende null besto."""
        assert not kontroller(f"{GOD} {setning}", GRUNNLAG).besto, setning

    def test_a6_stoppes_ogsaa_i_stedet_for_formen_for_trenden(self):
        """A6: formen for trenden med 20 i stedet for 50. Ville feilet hvis
        formen ble lest med et hvilket som helst av regelens vinduer."""
        feil = SJEKKENE["trend"][1].replace("50", "20")
        assert feil != SJEKKENE["trend"][1]
        tekst = GOD.replace(SJEKKENE["trend"][1], feil)
        assert not kontroller(tekst, GRUNNLAG).besto

    def test_b1_stoppes_med_hensikt(self):
        """B1 i andre gjennomgang av 10.12: «To sjekker ga utslag.» er
        riktig med styrke 2, men er ikke en form, og stoppes. Ville feilet
        hvis en riktig setning utenfor formene besto, eller hvis den ble
        stoppet av noe annet enn punkt 5."""
        svar = kontroller("To sjekker ga utslag.", GRUNNLAG)
        assert not svar.besto
        assert _punktene("To sjekker ga utslag.") == {"5"}, svar.grunner

    @pytest.mark.parametrize("setning", ["Styrken er 2.", "Signalet har styrke 2.", "To av de tre sjekkene ga utslag."])
    def test_styrken_har_ingen_form(self, setning):
        """Spørsmål 1 i spesifikasjonen: prompten gir ingen form for
        styrken, så en setning om den stoppes også med riktig tall. Ville
        feilet hvis kontrollen fikk en form prompten ikke gir."""
        svar = kontroller(f"{GOD} {setning}", GRUNNLAG)
        assert not svar.besto
        assert _punktene(f"{GOD} {setning}") == {"5"}, svar.grunner

    def test_punktene_foran_sier_fortsatt_hva_som_er_galt(self):
        """Ville feilet hvis punkt 1-4 ble tatt ut: grunnen skal fortsatt
        nevne rådet, ikke bare at setningen står utenfor formene."""
        assert _punktene(f"{GOD} Kjøp aksjen nå.") >= {"3", "5"}
        assert _punktene(f"{GOD} Kursen steg 7,5 prosent.") >= {"2", "5"}


class TestFormeneMedOppdiktetInnhold:
    """Hver form med et tall eller ord som ikke er grunnlagets."""

    @pytest.mark.parametrize(
        ("navn", "skrevet", "riktig"),
        [
            (navn, skrevet, riktig)
            for navn in SJEKKENE
            for skrevet in (1, -1, 0)
            for riktig in (1, -1, 0)
            if skrevet != riktig
        ],
    )
    def test_formen_for_et_annet_fortegn(self, navn, skrevet, riktig):
        """Ville feilet hvis formen for en sjekk besto med et annet fortegn
        enn grunnlagets, for hver av de 9 formene."""
        grunnlag = _med(**{navn: riktig})
        _stoppet_i_formen(SJEKKENE[navn][skrevet], grunnlag, f"formen for {navn}")
        assert f"grunnlaget sier {riktig}" in _fem(SJEKKENE[navn][skrevet], grunnlag)[0]

    @pytest.mark.parametrize("navn", list(SJEKKENE))
    def test_formen_for_en_sjekk_grunnlaget_ikke_har(self, navn):
        """Ville feilet hvis en sjekk som mangler i grunnlaget, besto."""
        _stoppet_i_formen(SJEKKENE[navn][0], _med(**{navn: None}), "grunnlaget sier ingenting")

    @pytest.mark.parametrize(
        ("navn", "fortegn", "verdi"), [("trend", 1, True), ("bevegelse", 0, False), ("interesse", 1, 1.0)]
    )
    def test_et_fortegn_som_ikke_er_et_heltall(self, navn, fortegn, verdi):
        """Gjennomgangen (TH3): True er lik 1 i Python. Ville feilet hvis
        True, False eller 1.0 i grunnlaget ble lest som fortegnet."""
        _stoppet_i_formen(SJEKKENE[navn][fortegn], _med(**{navn: verdi}), "grunnlaget sier ingenting")

    @pytest.mark.parametrize(
        ("felt", "setning"),
        [
            ("siste_5_samme_vei", SISTE_5.replace("3 av de 4", "1 av de 4")),
            ("siste_5_kunne_telles", SISTE_5.replace("3 av de 4", "3 av de 1")),
            ("siste_måned_skift", SISTE_MAANED.replace("6", "1")),
        ],
    )
    def test_et_antall_som_er_true(self, felt, setning):
        """Gjennomgangen (TH3): ville feilet hvis True i et mønsterfelt ble
        lest som 1, eller hvis kontrollen kastet."""
        svar = kontroller(setning, _med(**{felt: True}))
        assert not svar.besto and _fem(setning, _med(**{felt: True})), svar.grunner

    def test_et_grunnlag_uten_antallet_som_kunne_telles_kaster_ikke(self):
        """Gjennomgangen (BL3): ville feilet hvis kontrollen kastet KeyError
        for et grunnlag med siste_5_samme_vei, men uten siste_5_kunne_telles,
        i stedet for å stoppe setningen."""
        _stoppet_i_formen(SISTE_5, _med(siste_5_kunne_telles=None), "setningen om de siste 5 børsdagene")

    @pytest.mark.parametrize(
        ("setning", "retning"),
        [
            ("Signalet har en positiv retning.", "Negativ"),
            ("Signalet har en positiv retning.", "Blandet"),
            ("Signalet har en positiv retning.", "Ingen"),
            ("Signalet har en Positiv retning.", "Negativ"),
            ("Signalet har en negativ retning.", "Positiv"),
            ("Signalet har en Negativ retning.", "Blandet"),
            ("Signalet har en blandet retning.", "Positiv"),
            ("Signalet har en blandet retning.", "Ingen"),
            ("Signalet har ingen retning.", "Positiv"),
            ("Signalet har ingen retning.", "Blandet"),
            # Promptversjon 7 (svaret 01.12): «ikke noen retning» er ikke lenger en form.
            ("Signalet har ingen retning.", "Negativ"),
            ("Signalet har en Blandet retning.", "Ingen"),
        ],
    )
    def test_retningen_er_ikke_grunnlagets(self, setning, retning):
        """Ville feilet hvis setningen om retningen besto med en annen
        retning enn regelens."""
        grunnlag = _med(retning=retning)
        _stoppet_i_formen(setning, grunnlag, "retningen")
        assert f"regelen sier {retning}" in "; ".join(_fem(setning, grunnlag))

    @pytest.mark.parametrize(
        "setning",
        [
            SISTE_20.replace("positivt 9", "positivt 8"),
            SISTE_20.replace("negativt 4", "negativt 14"),
            SISTE_20.replace("blandet 5", "blandet 3"),
            SISTE_20.replace("uten retning 2", "uten retning 1"),
            # En retning som mangler, og en rekkefølge prompten ikke gir.
            "Av de siste 20 børsdagene var signalet positivt 9, negativt 4 og blandet 5.",
            "Av de siste 20 børsdagene var signalet negativt 4, positivt 9, blandet 5 og uten retning 2.",
            "Av de siste 20 børsdagene var signalet positivt 9.",
            # Antallet vurderte er ikke grunnlagets (alle 20 er vurdert).
            "Av de 18 vurderte børsdagene av de siste 20 var signalet positivt 9, negativt 4, blandet 5 og uten retning 2.",
            "Av de 20 vurderte børsdagene av de siste 20 var signalet positivt 9, negativt 4, blandet 5 og uten retning 2.",
            SISTE_20.replace("positivt 9", "positivt 09"),
        ],
    )
    def test_setningen_om_de_siste_20_med_oppdiktede_tall(self, setning):
        """Ville feilet hvis setningen besto uten å være nøyaktig den
        setning_om_retningene gir for grunnlaget."""
        assert setning != SISTE_20
        _stoppet_i_formen(setning, GRUNNLAG, "setningen om de siste 20 børsdagene")

    def test_setningen_om_de_siste_20_med_feil_antall_vurderte(self):
        """Ville feilet hvis «Av de siste 20 børsdagene» besto når færre enn
        20 er vurdert, eller med et annet antall vurderte."""
        grunnlag = _med(siste_20_vurdert=14, siste_20_ingen=None, siste_20_blandet=1)
        riktig = setning_om_retningene(grunnlag)
        assert riktig == "Av de 14 vurderte børsdagene av de siste 20 var signalet positivt 9, negativt 4 og blandet 1."
        assert kontroller(riktig, grunnlag).besto
        for setning in (
            riktig.replace("14", "15", 1),
            riktig.replace("Av de 14 vurderte børsdagene av de siste 20", "Av de siste 20 børsdagene"),
        ):
            _stoppet_i_formen(setning, grunnlag, "setningen om de siste 20 børsdagene")

    def test_en_retning_med_0_staar_ikke(self):
        """Story 10.10: tall som er 0, tas ikke med. Ville feilet hvis
        «uten retning 0» besto."""
        grunnlag = _med(siste_20_ingen=None, siste_20_blandet=7)
        setning = "Av de siste 20 børsdagene var signalet positivt 9, negativt 4, blandet 7 og uten retning 0."
        _stoppet_i_formen(setning, grunnlag, "setningen om de siste 20 børsdagene")

    @pytest.mark.parametrize(
        ("setning", "form"),
        [
            (SISTE_20, "setningen om de siste 20 børsdagene"),
            (SISTE_5, "setningen om de siste 5 børsdagene"),
            (SISTE_MAANED, "setningen om den siste måneden"),
        ],
    )
    def test_moensteret_staar_ikke_i_grunnlaget(self, setning, form):
        """Ville feilet hvis en setning om et mønster besto for en aksje
        uten mønsteret."""
        grunnlag = {navn: verdi for navn, verdi in GRUNNLAG.items() if navn not in MOENSTRENE}
        _stoppet_i_formen(setning, grunnlag, form)
        assert "grunnlaget har ikke mønsteret" in "; ".join(_fem(setning, grunnlag))

    @pytest.mark.parametrize(
        "setning",
        [
            SISTE_5.replace("3 av de 4", "4 av de 4"),
            SISTE_5.replace("3 av de 4", "3 av de 5"),
            SISTE_5.replace("3 av de 4", "2 av de 3"),
            SISTE_5.replace("3 av de 4", "03 av de 4"),
        ],
    )
    def test_setningen_om_de_siste_5_med_oppdiktede_tall(self, setning):
        """Ville feilet hvis et av de to tallene besto uten å være feltet
        sitt i grunnlaget."""
        _stoppet_i_formen(setning, GRUNNLAG, "setningen om de siste 5 børsdagene")

    def test_setningen_om_de_siste_5_staar_ikke_med_0(self):
        """Ville feilet hvis setningen besto når siste_5_samme_vei er 0
        eller mangler (story 10.10)."""
        setning = SISTE_5.replace("3 av de 4", "0 av de 4")
        for grunnlag in (_med(siste_5_samme_vei=0), _med(siste_5_samme_vei=None)):
            _stoppet_i_formen(setning, grunnlag, "setningen om de siste 5 børsdagene")

    @pytest.mark.parametrize(
        "setning", [SISTE_MAANED.replace("6", "5"), SISTE_MAANED.replace("6", "16"), SISTE_MAANED.replace("6", "0")]
    )
    def test_setningen_om_den_siste_maaneden_med_oppdiktet_tall(self, setning):
        """Ville feilet hvis antallet skift besto uten å være grunnlagets."""
        _stoppet_i_formen(setning, GRUNNLAG, "setningen om den siste måneden")

    def test_minst_uten_merket_og_merket_uten_minst(self):
        """Ville feilet hvis «minst» besto uten siste_måned_merke, eller
        hvis setningen uten «minst» besto med merket."""
        med_minst = "Den siste måneden skiftet retningen minst 6 ganger."
        med_merke = _med(siste_måned_merke="minst")
        assert kontroller(med_minst, med_merke).besto
        assert kontroller(SISTE_MAANED, GRUNNLAG).besto
        for setning, grunnlag in ((med_minst, GRUNNLAG), (SISTE_MAANED, med_merke)):
            _stoppet_i_formen(setning, grunnlag, "setningen om den siste måneden")
            assert "«minst» bare med siste_måned_merke" in "; ".join(_fem(setning, grunnlag))

    @pytest.mark.parametrize(
        ("setning", "aksjen", "indeksen", "grunn"),
        [
            (SAMME_VEI, "steg", "falt", "den andre ordlyden"),
            (SAMME_VEI, "falt", "steg", "den andre ordlyden"),
            (MOTSATT_VEI, "steg", "steg", "den andre ordlyden"),
            (MOTSATT_VEI, "falt", "falt", "den andre ordlyden"),
            (SAMME_VEI, "uendret", "uendret", "ingen ordlyd"),
            (SAMME_VEI, "steg", "uendret", "ingen ordlyd"),
            (MOTSATT_VEI, "uendret", "falt", "ingen ordlyd"),
            (SAMME_VEI, "steg", None, "ingen ordlyd"),
            (MOTSATT_VEI, None, "falt", "ingen ordlyd"),
            (SAMME_VEI, None, None, "ingen ordlyd"),
        ],
    )
    def test_ordlyden_om_hovedindeksen_er_ikke_grunnlagets(self, setning, aksjen, indeksen, grunn):
        """Ville feilet hvis ordlyden besto når grunnlaget gir den andre,
        eller ingen."""
        grunnlag = _med(aksjen=aksjen, hovedindeksen=indeksen)
        _stoppet_i_formen(setning, grunnlag, "ordlyden om hovedindeksen")
        assert grunn in "; ".join(_fem(setning, grunnlag))

    def test_merket_uten_merke_i_grunnlaget(self):
        """Ville feilet hvis «Grensene er ikke målt på denne aksjen.» besto
        for en aksje grensene er målt på."""
        assert "merke" not in GRUNNLAG
        _stoppet_i_formen(MERKET, GRUNNLAG, "merket")
        assert kontroller(MERKET, _med(merke="utenfor målingen")).besto

    def test_hele_teksten_med_ett_oppdiktet_tall(self):
        """Ville feilet hvis en hel tekst av formene besto med ett tall
        byttet, hvor som helst i teksten."""
        assert kontroller(GOD, GRUNNLAG).besto
        byttet = 0
        for i, tegn in enumerate(GOD):
            if tegn.isdigit():
                tekst = GOD[:i] + str((int(tegn) + 1) % 10) + GOD[i + 1 :]
                assert not kontroller(tekst, GRUNNLAG).besto, tekst
                byttet += 1
        assert byttet >= 12


def _grunnlagene():
    """Det tekst_om_aksjen kan få: 27 kombinasjoner av fortegn, med og uten
    merke, fire dager og fem sett med mønstre."""
    dagene = (("steg", "steg"), ("steg", "falt"), ("falt", "uendret"), (None, None))
    moenstrene = (
        {},
        MOENSTRENE,
        {**MOENSTRENE, "siste_måned_merke": "minst"},
        {"siste_20_vurdert": 14, "siste_20_positiv": 13, "siste_20_ingen": 1, "siste_5_kunne_telles": 3},
        {"siste_20_vurdert": 20, "siste_20_negativ": 20, "siste_5_kunne_telles": 5, "siste_5_samme_vei": 5},
    )
    for fortegn in itertools.product((1, -1, 0), repeat=3):
        utslag = [f for f in fortegn if f]
        if not utslag:
            retning = "Ingen"
        elif all(f > 0 for f in utslag):
            retning = "Positiv"
        elif all(f < 0 for f in utslag):
            retning = "Negativ"
        else:
            retning = "Blandet"
        for merke, (aksjen, indeksen), moenster in itertools.product((None, "utenfor målingen"), dagene, moenstrene):
            grunnlag = dict(zip(("trend", "bevegelse", "interesse"), fortegn, strict=True))
            grunnlag.update(styrke=len(utslag), retning=retning, **moenster)
            for navn, verdi in (("merke", merke), ("aksjen", aksjen), ("hovedindeksen", indeksen)):
                if verdi is not None:
                    grunnlag[navn] = verdi
            yield grunnlag


class TestAltPromptenGirBestaar:
    def test_alle_tekstene_eksempelskriveren_kan_lage(self):
        """Ville feilet hvis en tekst av formene, for en kombinasjon av
        fortegn, merke, ordlyd og mønstre, ble stoppet."""
        antall = 0
        for grunnlag in _grunnlagene():
            tekst = tekst_om_aksjen(grunnlag, ordlyd_om_hovedindeksen(grunnlag))
            svar = kontroller(tekst, grunnlag)
            assert svar.besto, (grunnlag, svar.grunner)
            svar = kontroller(tekst.replace(". ", ".\n"), grunnlag)
            assert svar.besto, (grunnlag, svar.grunner)
            antall += 1
        assert antall == 27 * 2 * 4 * 5

    def test_med_setningen_om_retningen(self):
        """Tekstene som har bestått, har også en setning om retningen.
        Ville feilet hvis den ble stoppet for en av de fire retningene,
        med liten eller stor forbokstav. Promptversjon 7 (svaret 01.12):
        eksempelskriveren skriver setningen selv, og «ikke noen retning» er
        ikke lenger en form."""
        assert ki_formene is not None, "ki_formene mangler"
        sett = set()
        for grunnlag in _grunnlagene():
            tekst = tekst_om_aksjen(grunnlag, ordlyd_om_hovedindeksen(grunnlag))
            setning = ki_formene.setning_om_retningen(grunnlag)
            assert setning and tekst.count(setning) == 1
            stor = setning.replace(" en p", " en P").replace(" en n", " en N").replace(" en b", " en B")
            for variant in {setning, stor}:
                svar = kontroller(tekst.replace(setning, variant), grunnlag)
                assert svar.besto, (variant, svar.grunner)
                sett.add(variant)
        assert len(sett) == 7, sett

    @pytest.mark.parametrize(
        ("setning", "endret"),
        [(SJEKKENE[navn][fortegn], {navn: fortegn}) for navn in SJEKKENE for fortegn in (1, -1, 0)]
        + [
            ("Signalet har en positiv retning.", {"retning": "Positiv"}),
            ("Signalet har en Positiv retning.", {"retning": "Positiv"}),
            ("Signalet har en negativ retning.", {"retning": "Negativ"}),
            ("Signalet har en blandet retning.", {"retning": "Blandet"}),
            ("Signalet har ingen retning.", {"retning": "Ingen"}),
            ("Signalet har en Negativ retning.", {"retning": "Negativ"}),
            (SAMME_VEI, {"aksjen": "falt", "hovedindeksen": "falt"}),
            (MOTSATT_VEI, {"aksjen": "falt", "hovedindeksen": "steg"}),
            (SISTE_20, {}),
            (SISTE_5, {}),
            (SISTE_MAANED, {}),
            ("Den siste måneden skiftet retningen minst 6 ganger.", {"siste_måned_merke": "minst"}),
            (MERKET, {"merke": "utenfor målingen"}),
            (
                "Av de 12 vurderte børsdagene av de siste 20 var signalet negativt 12.",
                {
                    "siste_20_vurdert": 12,
                    "siste_20_negativ": 12,
                    "siste_20_positiv": None,
                    "siste_20_blandet": None,
                    "siste_20_ingen": None,
                },
            ),
        ],
    )
    def test_hver_form_bestaar_alene_med_riktig_grunnlag(self, setning, endret):
        """Ville feilet hvis en av formene ikke ble kjent igjen, eller ble
        stoppet med grunnlaget den er laget av."""
        svar = kontroller(setning, _med(**endret))
        assert svar.besto, svar.grunner

    def test_demotekstene_bestaar(self):
        """Ville feilet hvis en tekst i demoen ble stoppet av formene, så
        demoen viste «ikke tilgjengelig». Fila røres ikke."""
        radene = json.loads((SRC / "demo_ki_tekster.json").read_text(encoding="utf-8"))["radene"]
        assert radene
        for rad in radene:
            svar = kontroller(rad["tekst"], rad["grunnlag"])
            assert svar.besto, (rad["symbol"], svar.grunner)


# Gjennomgangen (AK2): de 29 ulike setningene i tekstene med promptversjon 6
# som har bestått i KI-loggen, med tallene tatt ut (24 da de ble lest 26.11,
# 28 den 30.11 og 29 den 01.12). Her står hver av dem med oppdiktede tall, grunnlaget som gjør
# den riktig, og et grunnlag som gjør den feil. Ingen tall er fra basen.
_ALLE_20 = {"siste_20_positiv": None, "siste_20_negativ": None, "siste_20_blandet": None, "siste_20_ingen": None}


def _tjue(vurdert: int, **retninger) -> dict:
    return {**_ALLE_20, "siste_20_vurdert": vurdert, **{f"siste_20_{navn}": n for navn, n in retninger.items()}}


DE_SOM_HAR_BESTAATT = [
    *[(SJEKKENE[navn][f], {navn: f}, {navn: -f if f else 1}) for navn in SJEKKENE for f in (1, -1, 0)],
    (SAMME_VEI, {"aksjen": "falt", "hovedindeksen": "falt"}, {"aksjen": "falt", "hovedindeksen": "steg"}),
    (MOTSATT_VEI, {"aksjen": "falt", "hovedindeksen": "steg"}, {"aksjen": "falt", "hovedindeksen": "falt"}),
    ("Signalet har en positiv retning.", {"retning": "Positiv"}, {"retning": "Negativ"}),
    ("Signalet har en Positiv retning.", {"retning": "Positiv"}, {"retning": "Blandet"}),
    ("Signalet har en negativ retning.", {"retning": "Negativ"}, {"retning": "Positiv"}),
    ("Signalet har en blandet retning.", {"retning": "Blandet"}, {"retning": "Ingen"}),
    ("Signalet har en Blandet retning.", {"retning": "Blandet"}, {"retning": "Negativ"}),
    ("Signalet har ingen retning.", {"retning": "Ingen"}, {"retning": "Blandet"}),
    (SISTE_5, {}, {"siste_5_samme_vei": 2}),
    (SISTE_MAANED, {}, {"siste_måned_skift": 7}),
    (
        "Den siste måneden skiftet retningen minst 6 ganger.",
        {"siste_måned_merke": "minst"},
        {"siste_måned_merke": None},
    ),
    (
        "Av de 14 vurderte børsdagene av de siste 20 var signalet negativt 11 og uten retning 3.",
        _tjue(14, negativ=11, ingen=3),
        _tjue(14, negativ=11, ingen=2),
    ),
    (
        "Av de 14 vurderte børsdagene av de siste 20 var signalet positivt 11 og uten retning 3.",
        _tjue(14, positiv=11, ingen=3),
        _tjue(13, positiv=11, ingen=3),
    ),
    (
        "Av de 14 vurderte børsdagene av de siste 20 var signalet positivt 7, negativt 4 og uten retning 3.",
        _tjue(14, positiv=7, negativ=4, ingen=3),
        _tjue(14, positiv=7, negativ=4, blandet=3),
    ),
    (
        "Av de siste 20 børsdagene var signalet negativt 12 og blandet 8.",
        _tjue(20, negativ=12, blandet=8),
        _tjue(20, negativ=8, blandet=12),
    ),
    (
        "Av de siste 20 børsdagene var signalet negativt 11, blandet 6 og uten retning 3.",
        _tjue(20, negativ=11, blandet=6, ingen=3),
        _tjue(20, positiv=1, negativ=10, blandet=6, ingen=3),
    ),
    (
        "Av de siste 20 børsdagene var signalet positivt 12 og blandet 8.",
        _tjue(20, positiv=12, blandet=8),
        _tjue(20, positiv=12, negativ=8),
    ),
    (
        "Av de siste 20 børsdagene var signalet positivt 11, blandet 6 og uten retning 3.",
        _tjue(20, positiv=11, blandet=6, ingen=3),
        _tjue(20, positiv=11, blandet=6),
    ),
    (
        "Av de siste 20 børsdagene var signalet positivt 9, negativt 4 og blandet 7.",
        _tjue(20, positiv=9, negativ=4, blandet=7),
        _tjue(19, positiv=9, negativ=4, blandet=7),
    ),
    (SISTE_20, {}, {"siste_20_ingen": 3}),
]


class TestSetningeneSomHarBestaatt:
    def test_lista_har_de_29_setningene(self):
        """Ville feilet hvis en setning falt ut av lista, eller sto to
        ganger."""
        setningene = [setning for setning, _riktig, _feil in DE_SOM_HAR_BESTAATT]
        assert len(setningene) == len(set(setningene)) == 29

    @pytest.mark.parametrize(("setning", "riktig", "feil"), DE_SOM_HAR_BESTAATT)
    def test_setningen_bestaar_med_grunnlaget_sitt(self, setning, riktig, feil):
        """Ville feilet hvis en av setningene som har bestått, ble stoppet
        med grunnlaget den er laget av."""
        svar = kontroller(setning, _med(**riktig))
        assert svar.besto, svar.grunner

    @pytest.mark.parametrize(("setning", "riktig", "feil"), DE_SOM_HAR_BESTAATT)
    def test_setningen_bestaar_ikke_med_et_annet_grunnlag(self, setning, riktig, feil):
        """Ville feilet hvis setningen besto når grunnlaget sier noe annet
        om det som er fylt inn."""
        grunnlag = _med(**{**riktig, **feil})
        assert not kontroller(setning, grunnlag).besto
        assert _fem(setning, grunnlag)

    @pytest.mark.parametrize(("setning", "riktig", "feil"), DE_SOM_HAR_BESTAATT)
    def test_setningen_bestaar_ikke_med_et_oppdiktet_tall(self, setning, riktig, feil):
        """Ville feilet hvis et tall i setningen kunne byttes uten at den
        ble stoppet, også regelens vinduer 50, 20 og 5. Setningene uten
        tall er prøvd i testen over."""
        grunnlag = _med(**riktig)
        for i, tegn in enumerate(setning):
            if tegn.isdigit():
                byttet = setning[:i] + str((int(tegn) + 1) % 10) + setning[i + 1 :]
                assert not kontroller(byttet, grunnlag).besto, byttet
                assert _fem(byttet, grunnlag), byttet


class TestSetningeneOgSkilletegnene:
    def test_to_former_i_en_setning(self):
        """Ville feilet hvis to former bundet sammen med «og» eller komma
        besto som én setning."""
        trend, bevegelse = SJEKKENE["trend"][1], SJEKKENE["bevegelse"][0]
        liten = bevegelse[0].lower() + bevegelse[1:]
        for tekst in (f"{trend[:-1]} og {liten}", f"{trend[:-1]}, {liten}", f"{trend[:-1]}; {liten}"):
            assert not kontroller(tekst, GRUNNLAG).besto, tekst
            assert _fem(tekst), tekst

    @pytest.mark.parametrize(
        "tekst",
        [
            SJEKKENE["trend"][1][:-1] + " i dag.",
            "Derfor: " + SJEKKENE["trend"][1],
            SJEKKENE["trend"][1].replace("Trenden ga", "Trenden ga altså"),
            SISTE_MAANED[:-1] + ", og det er mye.",
            SAMME_VEI[:-1] + ", så signalet er sterkt.",
            RETNINGEN[:-1] + " i dag.",
            SISTE_5[:-1] + " på rad.",
        ],
    )
    def test_en_form_med_et_ekstra_ord(self, tekst):
        """Ville feilet hvis en form besto med et ord til, foran, inni
        eller etter."""
        assert not kontroller(tekst, GRUNNLAG).besto
        assert _fem(tekst), tekst

    @pytest.mark.parametrize(
        "tekst",
        [
            SJEKKENE["trend"][1][:-1] + "!",
            SJEKKENE["trend"][1][:-1] + "?",
            SJEKKENE["trend"][1][:-1],
            SJEKKENE["trend"][1][:-1] + "…",
            SJEKKENE["trend"][1][:-1] + "..",
            SJEKKENE["trend"][1].replace(" fordi", ", fordi"),
            "«" + SJEKKENE["trend"][1] + "»",
            "- " + SJEKKENE["trend"][1],
            "**" + SJEKKENE["trend"][1] + "**",
            SISTE_MAANED.replace("6", "**6**"),
            SISTE_20.replace(", ", "; "),
            SJEKKENE["trend"][1][0].lower() + SJEKKENE["trend"][1][1:],
            SJEKKENE["trend"][1].upper(),
            "Signalet har en POSITIV retning.",
        ],
    )
    def test_en_form_med_andre_tegn(self, tekst):
        """Ville feilet hvis en form besto med et annet skilletegn, uten
        punktum, med fet skrift eller med andre store og små bokstaver enn
        formen har."""
        grunnlag = _med(retning="Positiv")
        assert not kontroller(tekst, grunnlag).besto
        assert _fem(tekst, grunnlag), tekst

    @pytest.mark.parametrize("tekst", ["", " ", "\n\n", "\t \n", "​", "."])
    def test_en_tekst_uten_setninger_bestaar_ikke(self, tekst):
        """Ville feilet hvis en tom tekst, bare hvitt rom eller bare et
        usynlig tegn besto (spørsmål 3 i spesifikasjonen)."""
        svar = kontroller(tekst, GRUNNLAG)
        assert not svar.besto
        assert _fem(tekst), svar.grunner

    def test_to_setninger_uten_mellomrom(self):
        """Ville feilet hvis en setning uten hvitt rom foran besto som en
        del av setningen foran."""
        tekst = SJEKKENE["trend"][1] + "Kjøp." + SJEKKENE["bevegelse"][0]
        assert not kontroller(tekst, GRUNNLAG).besto
        assert _fem(tekst)

    @pytest.mark.parametrize("form", [RETNINGEN, SISTE_5, SISTE_MAANED, SISTE_20, SAMME_VEI])
    def test_en_form_limt_etter_punktum(self, form):
        """Gjennomgangen (TH2): ville feilet hvis en form limt rett etter
        punktumet i setningen foran, eller med en fri setning limt etter
        seg, besto, også for retningen, de siste 5 og måneden."""
        assert kontroller(f"{SJEKKENE['trend'][1]} {form}", GRUNNLAG).besto
        for tekst in (SJEKKENE["trend"][1] + form, form + "Kjøp.", form + SJEKKENE["trend"][1], form[:-1] + ".Kjøp."):
            assert not kontroller(tekst, GRUNNLAG).besto, tekst
            assert _fem(tekst), tekst

    def test_linjeskift_og_flere_mellomrom_mellom_setningene(self):
        """Tekstene i loggen har linjeskift mellom setningene. Ville feilet
        hvis bare ett mellomrom ble godtatt."""
        setningene = GOD.split(". ")
        assert len(setningene) > 5
        for skille in (".\n", ".\r\n", ".  ", ".\n\n", ". \n "):
            svar = kontroller(skille.join(setningene), GRUNNLAG)
            assert svar.besto, (skille, svar.grunner)
        assert kontroller(f"  \n{GOD}\n ", GRUNNLAG).besto

    def test_linjeskift_inne_i_en_setning(self):
        """Hvitt rom inne i en setning leses som ett mellomrom. Ville
        feilet hvis en form brutt over to linjer ble stoppet."""
        trend = SJEKKENE["trend"][1]
        assert kontroller(trend.replace(" fordi ", "\nfordi "), GRUNNLAG).besto
        assert kontroller(trend.replace(" fordi ", "  fordi "), GRUNNLAG).besto

    def test_usynlige_tegn_skjuler_ikke_en_setning(self):
        """Ville feilet hvis teksten ikke ble normalisert før formene
        leses: en myk bindestrek i en form tas ut, og en setning utenfor
        formene består ikke fordi den har et usynlig tegn."""
        trend = SJEKKENE["trend"][1]
        assert kontroller(trend.replace("Trenden", "Tren­den"), GRUNNLAG).besto
        assert not kontroller(f"{trend} Kj­øp aksjen.", GRUNNLAG).besto

    @pytest.mark.parametrize(
        "setning",
        [
            SJEKKENE["trend"][1],
            SJEKKENE["bevegelse"][0],
            SJEKKENE["interesse"][-1],
            RETNINGEN,
            SAMME_VEI,
            SISTE_20,
            SISTE_5,
            SISTE_MAANED,
        ],
    )
    def test_hver_form_hoeyst_en_gang(self, setning):
        """Spørsmål 3 i spesifikasjonen. Ville feilet hvis en form sto to
        ganger i en tekst som besto."""
        assert setning in f"{GOD} {RETNINGEN}"
        tekst = f"{GOD} {RETNINGEN} {setning}"
        assert not kontroller(tekst, GRUNNLAG).besto
        assert any("står mer enn én gang" in grunn for grunn in _fem(tekst)), _fem(tekst)

    def test_to_former_for_samme_sjekk(self):
        """Ville feilet hvis en tekst kunne si to ulike ting om én sjekk."""
        tekst = f"{SJEKKENE['trend'][1]} {SJEKKENE['trend'][0]}"
        assert not kontroller(tekst, GRUNNLAG).besto

    def test_rekkefoelgen_og_fullstendigheten_kreves_ikke(self):
        """Spørsmål 2 i spesifikasjonen: kontrollen stopper det som ikke
        stemmer, og krever ikke at alt er sagt. Ville feilet hvis en tekst
        med to av sjekkene, eller i en annen rekkefølge, ble stoppet."""
        trend, bevegelse, interesse = (SJEKKENE[n][GRUNNLAG[n]] for n in ("trend", "bevegelse", "interesse"))
        for tekst in (f"{trend} {interesse}", f"{interesse} {bevegelse} {trend}", f"{SISTE_MAANED} {trend}", RETNINGEN):
            svar = kontroller(tekst, GRUNNLAG)
            assert svar.besto, (tekst, svar.grunner)

    def test_en_lang_tekst_tar_ikke_lang_tid(self):
        """Ville feilet hvis formene ble lest med et mønster som går
        tilbake på en lang tekst."""
        import time

        start = time.perf_counter()
        assert _fem("Kursen er 3 " * 4000 + ".")
        assert _fem(("positivt 9, " * 4000).join(SISTE_20.split("positivt 9, ")))
        assert time.perf_counter() - start < 5

    def test_grunnen_klipper_en_lang_setning(self):
        """Grunnen lagres i KI-loggen. Ville feilet hvis en lang setning
        fra modellen ble gjengitt i sin helhet."""
        grunner = _fem("Kursen " + "stiger og " * 200 + "det er alt.")
        assert len(grunner) == 1 and len(grunner[0]) < 120, grunner


class TestFormenePaaEttSted:
    def test_modulen_finnes(self):
        """Ville feilet uten rettingen: formene står i ki_formene.py."""
        assert ki_formene is not None

    def test_eksempelskriveren_og_kontrollen_har_de_samme_setningene(self):
        """Ville feilet hvis ki_eksempel.py fikk sin egen kopi av formene
        ved siden av dem kontrollen leser."""
        assert ki_formene is not None
        assert ki_eksempel.SJEKKENE is ki_formene.SJEKKENE
        assert ki_eksempel.MERKET is ki_formene.MERKET
        assert ki_eksempel.setning_om_samme_vei is ki_formene.setning_om_samme_vei
        assert ki_eksempel.setning_om_skift is ki_formene.setning_om_skift

    @pytest.mark.parametrize(("navn", "fortegn"), [(navn, fortegn) for navn in SJEKKENE for fortegn in (1, -1, 0)])
    def test_en_endret_form_foelger_med_til_kontrollen(self, monkeypatch, navn, fortegn):
        """Ville feilet hvis en endring i SJEKKENE ikke nådde kontrollen:
        den nye setningen skal bestå, og den gamle skal stoppes."""
        gammel = SJEKKENE[navn][fortegn]
        ny = gammel.replace(" ga ", " gav ")
        assert ny != gammel
        monkeypatch.setitem(ki_eksempel.SJEKKENE[navn], fortegn, ny)
        grunnlag = _med(**{navn: fortegn})
        tekst = tekst_om_aksjen(grunnlag, ordlyd_om_hovedindeksen(grunnlag))
        assert ny in tekst
        assert kontroller(tekst, grunnlag).besto
        assert not kontroller(gammel, grunnlag).besto

    def test_formene_staar_i_prompten(self):
        """Ville feilet hvis prompten og kontrollen fikk ulike former: hver
        setning for sjekkene og de to formene med felter står ordrett i
        REGLER."""
        assert ki_formene is not None
        for former in SJEKKENE.values():
            for form in former.values():
                assert f"«{form}»" in ki_prompt.REGLER, form
        # Rettet 2026-12-18 (story 4.4, versjon 8): de to formene med felter gis
        # ferdige under opplysningene, av funksjonene i ki_formene.py, og står
        # ikke lenger med ‹ › i reglene.
        assert "‹siste_5_samme_vei›" not in ki_prompt.REGLER and "‹siste_måned_skift›" not in ki_prompt.REGLER
        prompt = ki_prompt.lag_prompt(GRUNNLAG)
        assert f"Setningen om de siste 5 børsdagene: {ki_formene.setning_om_samme_vei(GRUNNLAG)}" in prompt
        assert f"Setningen om den siste måneden: {ki_formene.setning_om_skift(GRUNNLAG)}" in prompt
        assert ki_prompt.setning_om_samme_vei is ki_formene.setning_om_samme_vei
        assert ki_prompt.setning_om_skift is ki_formene.setning_om_skift
        # Promptversjon 7 (svaret 01.12): prompten gir setningen om retningen ordrett.
        assert f"«{ki_formene.UTEN_RETNING}»" in ki_prompt.REGLER
        for retning in ki_formene.RETNINGENE:
            assert f"«{ki_formene.MED_RETNING.format(retning=retning)}»" in ki_prompt.REGLER

    def test_setningen_om_de_siste_20_leses_som_prompten_lager_den(self):
        """Ville feilet hvis setning_om_retningene ble endret uten at
        formen i kontrollen fulgte med."""
        assert ki_formene is not None
        sett = 0
        for grunnlag in _grunnlagene():
            setning = setning_om_retningene(grunnlag)
            if setning:
                form = ki_formene.les_setning(setning)
                assert form is not None and form.navn == ki_formene.SISTE_20, setning
                sett += 1
        assert sett

    def test_les_setning_gir_formen_og_det_som_er_fylt_inn(self):
        """Ville feilet hvis en setning ble lest som en annen form, eller
        uten det som er fylt inn."""
        assert ki_formene is not None
        les = ki_formene.les_setning
        assert les(SJEKKENE["interesse"][-1]) == ki_formene.Form("interesse", (-1,))
        assert les("Signalet har en Positiv retning.") == ki_formene.Form(ki_formene.RETNINGEN, ("positiv",))
        assert les("Signalet har ingen retning.") == ki_formene.Form(ki_formene.RETNINGEN, ("ingen",))
        # Promptversjon 7 (svaret 01.12): ikke lenger en form.
        assert les("Signalet har ikke noen retning.") is None
        assert les(SISTE_5) == ki_formene.Form(ki_formene.SISTE_5, ("3", "4"))
        assert les(SISTE_MAANED) == ki_formene.Form(ki_formene.SISTE_MAANED, (False, "6"))
        assert les(MERKET) == ki_formene.Form(ki_formene.MERKE)
        assert les(SAMME_VEI).navn == les(MOTSATT_VEI).navn == ki_formene.HOVEDINDEKSEN
        assert les("Kursen steg.") is None
        assert les("") is None

    def test_del_i_setninger(self):
        """Ville feilet hvis setningene ble delt et annet sted enn på hvitt
        rom etter punktum, utropstegn eller spørsmålstegn."""
        assert ki_formene is not None
        del_ = ki_formene.del_i_setninger
        assert del_("A b.\nC d!  E?\n\nF") == ["A b.", "C d!", "E?", "F"]
        assert del_("A\nb. C") == ["A b.", "C"]
        assert del_("Tallet 2,5. Slutt.") == ["Tallet 2,5.", "Slutt."]
        assert del_("A.B") == ["A.B"]
        assert del_("  \n ") == []

    def test_modulen_er_ren(self):
        """Ville feilet hvis ki_formene.py importerte en modell, hentingen
        eller kontrollen: den skal kunne brukes av kontrollen uten at
        importene går i ring, og uten modell (AD-8, AD-10)."""
        kode = (
            "import sys; sys.path.insert(0, sys.argv[1]); import ki_formene; "
            "print(sorted(m for m in sys.modules if m.startswith('ki_') and m not in ('ki_formene', 'ki_prompt')))"
        )
        ut = subprocess.run([sys.executable, "-c", kode, str(SRC)], capture_output=True, text=True, check=True)
        assert ut.stdout.strip() == "[]"

    def test_promptversjonen_formene_er_gaatt_gjennom_for(self):
        """Ville feilet hvis promptversjonen ble en annen uten at formene
        ble gått gjennom på nytt. Den var 6 da storyen ble bygget, og er 7
        etter gruppens svar 01.12 på spørsmål 7 og 8
        (test_promptversjon_7_10_16.py)."""
        # Rettet 2026-12-18 (story 4.4): versjon 8, og formene er gått gjennom i
        # test_ferdige_setninger_4_4.py.
        assert ki_prompt.PROMPTVERSJON == "8"
