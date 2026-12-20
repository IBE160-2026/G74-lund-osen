"""Story 10.16, gruppens svar 01.12 kl. 10:07 på spørsmål 7 og 8:
promptversjon 7 - FR-603, FR-605, NFR-06.

Prompten sier at teksten bare kan ha formene, hver form gis ordrett, også
merket og en form for retningen, og linjene som ba om andre setninger, er
tatt ut. Kontrollen og formene skal stemme med prompten: hver form prompten
gir, består punkt 5 med grunnlaget den er gitt for, og kontrollen godtar
ingen form prompten ikke gir. Unntaket er retningen med stor forbokstav
(spesifikasjonen, «Svarene 01.12 og promptversjon 7»).

Ingen test kaller en modell eller gjør nettkall (AD-8), og ingen test leser
eller skriver en base.
"""

import json
import re
from pathlib import Path

import pytest

import ki_formene
import ki_prompt
from ki_eksempel import EksempelModell, tekst_om_aksjen
from ki_kontroll import kontroller
from ki_prompt import REGLER, UTENFOR, lag_prompt, ordlyd_om_hovedindeksen
from test_formene_10_16 import GRUNNLAG, _grunnlagene

SRC = Path(ki_prompt.__file__).resolve().parent
SJEKKENE = ki_formene.SJEKKENE
MERKET = ki_formene.MERKET
RETNINGSSETNINGENE = {
    "Positiv": "Signalet har en positiv retning.",
    "Negativ": "Signalet har en negativ retning.",
    "Blandet": "Signalet har en blandet retning.",
    "Ingen": "Signalet har ingen retning.",
}
# Linjene i versjon 6 som ba om andre setninger enn formene.
TATT_UT = (
    "Forklaringen skal være lett å forstå for en som ikke kjenner reglene.",
    "Si med vanlige ord hva sjekken måler og hva den ga",
    "Beskriv hver sjekk slik fortegnet står i opplysningene",
    "Når du sier noe om én sjekk, bruk navnet på sjekken",
    "«ingen sjekk» bare når styrken er 0",
    "Når du nevner flere sjekker, ta dem i rekkefølgen",
    "skriv at signalet ikke har noen retning",
    "Du kan vise til dem",
    "se endringen i tabellen",
    "Du kan forklare regelen",
    "Når du forklarer regelen, bruk «fordi»",
    "Etter «fordi» står «ikke» foran verbet",
    "Si at grensene ikke er målt på denne aksjen",
    # Gjennomgangen av promptversjon 7 (GT1, GT2): linjer fra versjon 6 som
    # kunne leses som lov til en setning utenfor formene.
    "Mangler feltet, skal du ikke si noe om hvordan aksjen gikk",
    "Skriv utslagene med ord, ikke som tall",
    "andre tall enn antallene i opplysningene og regelens faste tall",
    "Setningene om mønstrene kan likevel si",
    "Etter sjekkene kommer",
    "da tar du ikke med den delen av formen",
)
# Gjennomgangen (TH2): de ni formene for sjekkene og den første regelen,
# skrevet for hånd her og ikke hentet fra koden.
DE_NI = (
    "Trenden ga et positivt utslag fordi kursen ligger over snittet for de siste 50 børsdagene.",
    "Trenden ga et negativt utslag fordi kursen ligger under snittet for de siste 50 børsdagene.",
    "Trenden ga ikke utslag fordi kursen ligger nær snittet for de siste 50 børsdagene.",
    "Bevegelsen ga et positivt utslag fordi kursen steg mer enn den vanligvis svinger.",
    "Bevegelsen ga et negativt utslag fordi kursen falt mer enn den vanligvis svinger.",
    "Bevegelsen ga ikke utslag fordi dagens endring ikke var stor.",
    "Interessen ga et positivt utslag fordi det ble handlet mer enn vanlig på en dag kursen steg.",
    "Interessen ga et negativt utslag fordi det ble handlet mer enn vanlig på en dag kursen falt.",
    "Interessen ga ikke utslag fordi det ikke ble handlet mye mer enn vanlig.",
)
FOERSTE_REGEL = (
    "- Teksten kan bare ha setningene i denne lista, ordrett, i denne rekkefølgen, og hver setning høyst én gang. "
    "Skriv ingen andre setninger, ingen innledning og ingen avslutning."
)
# Forbudene som står i reglene, ordrett. De ber ikke om noen setning.
# Rettet 2026-12-18 (story 4.4, versjon 8): linja om tall som er 0 er tatt ut, og
# linja om tallene viser til setningene under opplysningene.
FORBUDENE = (
    "- De eneste tallene i teksten er de som står i setningene over og under opplysningene. Ikke nevn styrken, "
    "kurser, prosenter eller andre tall, og skriv ikke utslagene som tall.",
    "- Ikke si at en sjekk ga utslag når den ikke ga det, eller at den ga et annet utslag enn det som står i "
    "opplysningene.",
    "- Ikke bruk «skyldes» eller «indikerer».",
    "- Mønstrene sier bare hva som har skjedd. Ikke si hva de betyr for kursen videre, ikke sammenlign tallene med "
    "hverandre, og ikke finn mønstre selv. Ikke bruk ordene «mønster», «tendens», «pleier», «gjentar seg» eller "
    "«oftere».",
    "- Ikke si noe om bransjen, børsen eller hvor mange aksjer som steg eller falt. Appen skriver det selv over teksten.",
    "- Hovedindeksen og bransjen er ikke en del av regelen. Ikke si at de forklarer signalet.",
    "- Ikke si hvor lenge signalet har vart, om det er nytt, eller om det er første gang. Siden sier over teksten hvor "
    "lenge signalet har vart.",
    "- Ikke gi råd om å kjøpe, selge eller holde, ikke skriv «bør», «verdt å følge» eller «følg med», og ikke si noe "
    "om hva som vil skje.",
    "- Ikke gjett på årsaker, som nyheter, resultater eller kontrakter.",
)


def _reglene() -> list[str]:
    return REGLER.split("Regler for teksten:\n", 1)[1].splitlines()


def _linja(prompt: str, start: str) -> str | None:
    etter = prompt.split("\nOpplysningene:\n", 1)[1]
    return next((linje[len(start) :] for linje in etter.splitlines() if linje.startswith(start)), None)


def formene_i_prompten(grunnlag) -> list[str]:
    """Setningene prompten gir for grunnlaget, lest ut av promptteksten, i
    rekkefølgen reglene gir dem."""
    prompt = lag_prompt(grunnlag)
    setninger = []
    for navn in ("trend", "bevegelse", "interesse"):
        treff = re.search(rf"^  - {navn} 1: «(.+?)» -1: «(.+?)» 0: «(.+?)»$", prompt, re.MULTILINE)
        assert treff, navn
        setninger.append(treff.group({1: 1, -1: 2, 0: 3}[grunnlag[navn]]))
    treff = re.search(r"Positiv: «(.+?)» Negativ: «(.+?)» Blandet: «(.+?)» Ingen: «(.+?)»", prompt)
    assert treff, "retningen"
    setninger.append(treff.group(("Positiv", "Negativ", "Blandet", "Ingen").index(grunnlag["retning"]) + 1))
    # Rettet 2026-12-18 (story 4.4, versjon 8): setningene om de siste 5
    # børsdagene og den siste måneden står ferdige under opplysningene, som
    # de andre, og leses derfra.
    for start in (
        "Setningen om grensene: ",
        "Ordlyden om hovedindeksen: ",
        "Setningen om de siste 20 børsdagene: ",
        "Setningen om de siste 5 børsdagene: ",
        "Setningen om den siste måneden: ",
    ):
        if (setning := _linja(prompt, start)) is not None:
            setninger.append(setning)
    return setninger


class TestPromptenSierBareFormene:
    def test_versjonen_er_7(self):
        """Ville feilet uten rettingen: prompten er endret, og basen har
        tekster med versjon 6, så den nye er versjon 7 (FR-605).
        Rettet 2026-12-18 (story 4.4): versjon 8."""
        assert ki_prompt.PROMPTVERSJON == "8"

    def test_reglene_sier_at_teksten_bare_kan_ha_formene(self):
        """Ville feilet hvis reglene ikke sa at teksten bare kan ha
        setningene i lista, ordrett, og ingen andre, eller linja ikke kom
        med i prompten."""
        linjer = [linje for linje in _reglene() if "Skriv ingen andre setninger" in linje]
        assert len(linjer) == 1
        assert "bare" in linjer[0] and "ordrett" in linjer[0] and "høyst én gang" in linjer[0]
        assert linjer[0] == _reglene()[0]
        assert linjer[0] in lag_prompt(GRUNNLAG)
        assert "Du skriver ingen andre setninger." in REGLER.split("Regler for teksten:")[0]

    @pytest.mark.parametrize("linje", TATT_UT)
    def test_linjene_som_ba_om_andre_setninger_er_tatt_ut(self, linje):
        """Ville feilet hvis en linje som inviterer til en setning utenfor
        formene, sto igjen i reglene eller i linja om merket."""
        assert linje not in REGLER + UTENFOR

    def test_forbudene_staar(self):
        """Forbudene ber ikke om noen setning, og står. Ville feilet hvis
        linja om råd, årsaker, bransjen eller varigheten ble tatt ut."""
        reglene = "\n".join(_reglene())
        for del_ in (
            "- Ikke gi råd om å kjøpe, selge eller holde",
            "- Ikke gjett på årsaker, som nyheter, resultater eller kontrakter.",
            "- Ikke si noe om bransjen, børsen eller hvor mange aksjer som steg eller falt.",
            "- Ikke si hvor lenge signalet har vart",
            "- Hovedindeksen og bransjen er ikke en del av regelen.",
        ):
            assert del_ in reglene, del_

    @pytest.mark.parametrize(("navn", "fortegn"), [(n, f) for n in SJEKKENE for f in (1, -1, 0)])
    def test_hver_form_for_sjekkene_staar_ordrett(self, navn, fortegn):
        """Ville feilet hvis en form for en sjekk i reglene ikke var den
        kontrollen leser."""
        assert f"«{SJEKKENE[navn][fortegn]}»" in "\n".join(_reglene())

    @pytest.mark.parametrize(("retning", "setning"), list(RETNINGSSETNINGENE.items()))
    def test_formen_for_retningen_staar_ordrett(self, retning, setning):
        """Spørsmål 8: versjon 6 ga ingen form for retningen. Ville feilet
        hvis reglene ikke ga setningen for hver retning ordrett, ved navnet
        på retningen."""
        linjer = [linje for linje in _reglene() if "om retningen" in linje]
        assert len(linjer) == 1
        assert f"{retning}: «{setning}»" in linjer[0]
        assert ki_formene.setning_om_retningen({"retning": retning}) == setning

    def test_merket_gis_ordrett(self):
        """Spørsmål 7: versjon 6 sa «Si at grensene ikke er målt på denne
        aksjen.» Ville feilet hvis prompten for en egen aksje utenfor
        målingen ikke ga setningen ordrett, eller ga den uten merket."""
        med = lag_prompt({**GRUNNLAG, "merke": "Utenfor målingen"})
        assert _linja(med, "Setningen om grensene: ") == MERKET
        assert UTENFOR == f"\nSetningen om grensene: {MERKET}\n"
        assert MERKET not in lag_prompt(GRUNNLAG) and "Setningen om grensene: " not in lag_prompt(GRUNNLAG)
        assert any("«Setningen om grensene:»" in linje and "ordrett" in linje for linje in _reglene())

    def test_rekkefoelgen_i_reglene(self):
        """Ville feilet hvis reglene ga formene i en annen rekkefølge enn
        eksempelskriveren skriver dem: sjekkene, retningen, merket,
        hovedindeksen og mønstrene."""
        reglene = "\n".join(_reglene())
        steder = [
            reglene.index(del_)
            for del_ in (
                "  - trend 1:",
                "  - bevegelse 1:",
                "  - interesse 1:",
                "om retningen",
                "«Setningen om grensene:»",
                "«Ordlyden om hovedindeksen:»",
                "«Setningen om de siste 20 børsdagene:»",
                # Rettet 2026-12-18 (story 4.4, versjon 8): ferdige under opplysningene.
                "«Setningen om de siste 5 børsdagene:»",
                "«Setningen om den siste måneden:»",
            )
        ]
        assert steder == sorted(steder)


class TestGjennomgangenAvVersjon7:
    """Gjennomgangen 01.12 av promptversjon 7: GT1-GT4, TH1 og TH2."""

    def test_de_ni_formene_og_foerste_regel_staar_ordrett(self):
        """TH2. Ville feilet hvis en form for en sjekk, eller regelen om at
        teksten bare kan ha formene, ble endret i koden uten at denne lista,
        skrevet for hånd, ble endret."""
        reglene = _reglene()
        assert reglene[0] == FOERSTE_REGEL
        assert [form for former in SJEKKENE.values() for form in (former[1], former[-1], former[0])] == list(DE_NI)
        for form in DE_NI:
            assert sum(f"«{form}»" in linje for linje in reglene) == 1, form

    def test_forbudene_som_staar(self):
        """GT1 og GT3. Ville feilet hvis et forbud ble tatt ut, lagt til
        eller endret uten at lista her og spesifikasjonen ble endret: alt
        etter linja om mønstrene er forbudene, ordrett. «skyldes» og
        «indikerer» er beslutningen 16.10 kl. 22:33, og styrken har ingen
        form."""
        reglene = _reglene()
        # Rettet 2026-12-18 (story 4.4, versjon 8): «Til slutt mønstrene.»
        # Rettet 2026-12-19 (gruppens prøve, svaret kl. 16:50 (2)): linja om
        # merkelappene står mellom mønstrene og forbudene.
        start = next(i for i, linje in enumerate(reglene) if linje.startswith("- Til slutt mønstrene."))
        assert reglene[start + 1] == (
            "- Under opplysningene står hver ferdig setning etter en merkelapp som slutter med kolon. "
            "Ta bare med setningen etter kolon, aldri merkelappen."
        )
        assert tuple(reglene[start + 2 :]) == FORBUDENE
        for linje in FORBUDENE:
            assert linje in lag_prompt(GRUNNLAG)

    def test_feltet_aksjen_er_bare_med_for_ordlyden(self):
        """GT1. Ville feilet hvis linja om feltet aksjen kunne leses som at
        teksten kan si hvordan aksjen gikk når feltet står der."""
        linjer = [linje for linje in REGLER.splitlines() if linje.startswith("- aksjen:")]
        assert linjer == [
            "- aksjen: om aksjen selv steg, falt eller var uendret i dag. Feltet er bare med for ordlyden under, og "
            "teksten sier ikke selv hvordan aksjen gikk."
        ]
        assert "Teksten nevner ikke styrken." in REGLER.split("Regler for teksten:")[0]

    def test_rekkefoelgen_sies_paa_en_maate(self):
        """GT2. Ville feilet hvis linjene under opplysningene kom i en annen
        rekkefølge enn lista i reglene: grensene, ordlyden om hovedindeksen
        og setningen om de siste 20 børsdagene."""
        grunnlag = {**GRUNNLAG, "merke": "Utenfor målingen"}
        etter = lag_prompt(grunnlag).split("\nOpplysningene:\n", 1)[1]
        steder = [
            etter.index(start)
            for start in (
                "Setningen om grensene: ",
                "Ordlyden om hovedindeksen: ",
                "Setningen om de siste 20 børsdagene: ",
                # Rettet 2026-12-18 (story 4.4, versjon 8).
                "Setningen om de siste 5 børsdagene: ",
                "Setningen om den siste måneden: ",
            )
        ]
        assert steder == sorted(steder)
        assert sum(linje.startswith("- Til slutt mønstrene.") for linje in _reglene()) == 1

    @pytest.mark.parametrize(
        ("merke", "riktig", "feil"),
        [
            (None, "Den siste måneden skiftet retningen 1 gang.", "Den siste måneden skiftet retningen 1 ganger."),
            (
                "minst",
                "Den siste måneden skiftet retningen minst 1 gang.",
                "Den siste måneden skiftet retningen minst 1 ganger.",
            ),
        ],
    )
    def test_ett_skift_er_1_gang(self, merke, riktig, feil):
        """GT4. Ville feilet hvis prompten ba om «1 ganger», eller
        kontrollen godtok det, eller godtok «gang» ved et annet tall."""
        grunnlag = {**GRUNNLAG, "siste_måned_skift": 1}
        if merke:
            grunnlag["siste_måned_merke"] = merke
        assert ki_formene.setning_om_skift(grunnlag) == riktig
        assert kontroller(riktig, grunnlag).besto
        assert not kontroller(feil, grunnlag).besto
        # Rettet 2026-12-18 (story 4.4, versjon 8): appen gir setningen ferdig,
        # med «1 gang», under opplysningene.
        assert f"Setningen om den siste måneden: {riktig}" in lag_prompt(grunnlag)
        assert "ganger" not in lag_prompt(grunnlag).split("Setningen om den siste måneden: ", 1)[1]
        to = {**grunnlag, "siste_måned_skift": 2}
        assert ki_formene.setning_om_skift(to) == riktig.replace("1 gang.", "2 ganger.")
        assert not kontroller(riktig.replace("1 gang.", "2 gang."), to).besto
        assert kontroller(riktig.replace("1 gang.", "2 ganger."), to).besto

    def test_formene_kontrollen_kjenner_er_talt(self):
        """TH1. Ville feilet hvis kontrollen fikk en ny fast setning eller
        en ny form med tall uten at prompten og denne testen ble endret:
        les_setning leser bare de 13 faste setningene og de 4 formene med
        noe fylt inn."""
        import inspect

        faste = ki_formene.faste_setninger()
        assert len(faste) == 13
        assert [navn for navn, _moenster, _les in ki_formene.FORMENE_MED_INNHOLD] == [
            ki_formene.RETNINGEN,
            ki_formene.SISTE_20,
            ki_formene.SISTE_5,
            ki_formene.SISTE_MAANED,
        ]
        kilde = inspect.getsource(ki_formene.les_setning)
        assert kilde.count("return ") == 3 and kilde.count("faste_setninger()") == 1
        assert kilde.count("FORMENE_MED_INNHOLD") == 1


class TestKontrollenOgPromptenStemmer:
    def test_hver_form_prompten_gir_bestaar(self):
        """Ville feilet hvis prompten ga en setning kontrollen stopper, for
        en kombinasjon av fortegn, retning, merke, ordlyd og mønstre: da
        ville en modell som følger prompten, ikke få teksten vist."""
        antall = 0
        for grunnlag in _grunnlagene():
            setningene = formene_i_prompten(grunnlag)
            svar = kontroller("\n".join(setningene), grunnlag)
            assert svar.besto, (grunnlag, svar.grunner)
            for setning in setningene:
                assert kontroller(setning, grunnlag).besto, setning
            antall += 1
        assert antall == 27 * 2 * 4 * 5

    def test_eksempelskriveren_skriver_det_prompten_gir(self):
        """Ville feilet hvis eksempelteksten, som demoen viser, hadde en
        annen setning eller en annen rekkefølge enn prompten gir, for
        eksempel uten setningen om retningen."""
        for grunnlag in _grunnlagene():
            ventet = " ".join(formene_i_prompten(grunnlag))
            assert tekst_om_aksjen(grunnlag, ordlyd_om_hovedindeksen(grunnlag)) == ventet
            assert EksempelModell().lag_tekst(lag_prompt(grunnlag)).tekst == ventet

    def test_kontrollen_godtar_ingen_fast_setning_prompten_ikke_gir(self):
        """Ville feilet hvis kontrollen kjente en fast setning som ikke står
        i prompten, slik «Signalet har ikke noen retning.» og merket gjorde
        i versjon 6."""
        # Gjennomgangen (TH1): hver faste setning kontrollen kjenner, står i
        # en prompt lag_prompt lager, og ordlydene om hovedindeksen er ikke
        # lagt til for hånd.
        promptene = "".join(
            lag_prompt({**GRUNNLAG, "merke": "Utenfor målingen", "aksjen": aksjen, "hovedindeksen": "steg"})
            for aksjen in ("steg", "falt")
        )
        faste = list(ki_formene.faste_setninger())
        faste += [ki_formene.MED_RETNING.format(retning=retning) for retning in ki_formene.RETNINGENE]
        assert len(faste) == 16
        for setning in faste:
            assert setning in promptene, setning
            assert ki_formene.les_setning(setning) is not None, setning

    @pytest.mark.parametrize(
        "setning",
        [
            "Signalet har ikke noen retning.",
            "Signalet har Ingen retning.",
            "Signalet har en ingen retning.",
            "Signalet har en POSITIV retning.",
            "Signalet er positivt.",
            "Retningen er positiv.",
            "Grensene er ikke målt på aksjen.",
            "Grensene er ikke målt for denne aksjen.",
            "Aksjen er ikke blant aksjene grensene er målt på.",
        ],
    )
    def test_setninger_naer_formene_er_ikke_former(self, setning):
        """Ville feilet hvis kontrollen godtok en setning som ligner en
        form, men som prompten ikke gir."""
        assert ki_formene.les_setning(setning) is None
        for retning in ("Positiv", "Ingen"):
            grunnlag = {**GRUNNLAG, "retning": retning, "merke": "Utenfor målingen"}
            assert not kontroller(setning, grunnlag).besto

    @pytest.mark.parametrize("retning", ["Positiv", "Negativ", "Blandet"])
    def test_unntaket_retningen_med_stor_forbokstav(self, retning):
        """Det ene unntaket: prompten gir retningen med liten forbokstav,
        og kontrollen godtar den også med stor, fordi feltet i
        opplysningene har stor og tekster fra versjon 6 som har bestått,
        har det. Ville feilet hvis unntaket ble tatt ut uten at
        spesifikasjonen og denne testen ble endret, eller ble videre enn
        forbokstaven."""
        stor = f"Signalet har en {retning} retning."
        assert stor not in REGLER
        assert kontroller(stor, {**GRUNNLAG, "retning": retning}).besto
        assert not kontroller(stor, {**GRUNNLAG, "retning": "Ingen"}).besto
        assert not kontroller(stor.replace(retning, retning.upper()), {**GRUNNLAG, "retning": retning}).besto

    def test_formene_og_prompten_har_samme_kilde(self, monkeypatch):
        """Ville feilet hvis prompten hadde sin egen kopi av setningene:
        navnene i ki_prompt.py er de samme objektene som i ki_formene.py."""
        assert ki_prompt.SAMME_VEI is ki_formene.SAMME_VEI
        assert ki_prompt.MOTSATT_VEI is ki_formene.MOTSATT_VEI
        assert ki_prompt.ordlyd_om_hovedindeksen is ki_formene.ordlyd_om_hovedindeksen
        assert ki_prompt.setning_om_retningene is ki_formene.setning_om_retningene
        assert ki_prompt.regler() == REGLER
        monkeypatch.setitem(SJEKKENE["trend"], 1, "Trenden gav et positivt utslag.")
        assert "«Trenden gav et positivt utslag.»" in ki_prompt.regler()


class TestDemotekstene:
    def test_demotekstene_er_laget_med_versjon_7_og_bestaar(self):
        """Ville feilet hvis demotekstene sto igjen fra versjon 6, eller en
        av dem ble stoppet av kontrollen, så demoen viste en dag uten
        KI-tekst."""
        radene = json.loads((SRC / "demo_ki_tekster.json").read_text(encoding="utf-8"))["radene"]
        # Story 8.35: 17, med de fire som er skrevet for hånd i de samme formene.
        assert len(radene) == 17
        for rad in radene:
            assert rad["promptversjon"] == "7", rad["symbol"]
            svar = kontroller(rad["tekst"], rad["grunnlag"])
            assert rad["besto"] and svar.besto, (rad["symbol"], svar.grunner)

    def test_demotekstene_er_det_prompten_gir(self):
        """Ville feilet hvis en demotekst hadde en setning prompten ikke gir
        for grunnlaget i raden, eller manglet setningen om retningen."""
        radene = json.loads((SRC / "demo_ki_tekster.json").read_text(encoding="utf-8"))["radene"]
        for rad in radene:
            assert rad["tekst"].split("\n") == formene_i_prompten(rad["grunnlag"]) or rad["tekst"] == " ".join(
                formene_i_prompten(rad["grunnlag"])
            ), rad["symbol"]
