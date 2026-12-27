"""Story 10.2a: porten Modell, prompten og kontrollen i FR-603 - AD-2, AD-8.

Alt med en falsk modell. Ingen test kaller en ekte tjeneste, og nettsperren
i conftest.py stopper en som proever (story 4.0).
"""

import hashlib
import inspect
import json
import re
from datetime import date
from pathlib import Path

import pytest

import ki_formene
import ki_prompt
from ki_kontroll import AARSAKER, GJETNING, RAAD, kontroller
from ki_modell import Modell, ModellFeilet, Modellsvar, lag_ki_rad
from ki_prompt import (
    MOTSATT_VEI,
    ORDLYDEN,
    PROMPTVERSJON,
    REGLER,
    SAMME_VEI,
    SETNINGEN_20,
    UTENFOR,
    lag_prompt,
    ordlyd_om_hovedindeksen,
    setning_om_retningene,
)
from kilogg import Emne
from test_ki_dagen import bare_avtrykkets_python


def _eldre(svar) -> tuple[str, ...]:
    """Story 10.16: grunnene fra punkt 1-4. Punkt 5 stopper hver setning
    utenfor formene prompten gir (test_formene_10_16.py), saa testene her,
    som laaser punkt 1-4 med frie setninger, ser paa grunnene uten punkt 5."""
    return tuple(grunn for grunn in svar.grunner if not grunn.startswith("5:"))


def _foer_formene(tekst, grunnlag) -> tuple[str, ...]:
    """Grunnene fra punkt 1-4 for teksten (story 10.16)."""
    return _eldre(kontroller(tekst, grunnlag))


EMNE = Emne.aksje("EQNR", date(2026, 10, 15))
BLANDET = {"trend": 1, "bevegelse": 0, "interesse": -1, "styrke": 2, "retning": "Blandet"}
INGEN = {"trend": 0, "bevegelse": 0, "interesse": 0, "styrke": 0, "retning": "Ingen"}
EN_POSITIV = {"trend": 1, "bevegelse": 0, "interesse": 0, "styrke": 1, "retning": "Positiv"}
TRE_POSITIVE = {"trend": 1, "bevegelse": 1, "interesse": 1, "styrke": 3, "retning": "Positiv"}
REGELEN = "Trenden ga +1 og interessen -1."
# Story 10.9: de tre moenstrene i et grunnlag, som ki_grunnlag gir dem.
MOENSTRENE = {
    "siste_20_vurdert": 14,
    "siste_20_positiv": 6,
    "siste_20_negativ": 5,
    "siste_20_blandet": 2,
    "siste_20_ingen": 1,
    "siste_5_kunne_telles": 4,
    "siste_5_samme_vei": 3,
    "siste_måned_skift": 2,
}
# Story 10.16: en tekst består bare når hver setning er en av formene prompten
# gir, så teksten er formene for BLANDET og setningen om retningen. Før var den
# en fri tekst: «Kursen ligger over snittet for de siste 50 dagene, men …».
GOD_TEKST = (
    "Trenden ga et positivt utslag fordi kursen ligger over snittet for de siste 50 børsdagene. "
    "Bevegelsen ga ikke utslag fordi dagens endring ikke var stor. "
    "Interessen ga et negativt utslag fordi det ble handlet mer enn vanlig på en dag kursen falt. "
    "Signalet har en blandet retning."
)

# sha256 av promptteksten for hver versjon (FR-605). Endres teksten, maa
# PROMPTVERSJON opp og en ny linje inn her. Teksten til versjon 1 finnes bare
# i historikken, i src/ki_prompt.py paa 77ebf31 (gjennomgangen av 10.2c, ECH, BH9).
AVTRYKK = {
    "1": "8fa4608965a356110f97963f65ba85bb44c79e913d47b5b911dc06b51af7be72",
    "2": "4c697052292bf7069ed7ba0cb7600a8c67574c969fd4fcd184f4b854876df660",
    # Story 10.2e. Teksten til versjon 2 staar i src/ki_prompt.py paa 153aba8.
    # Versjon 3 ble rettet foer den ble flettet (gruppens svar 24.10 kl. 21:49),
    # og avtrykket ble satt paa nytt. Den foerste teksten staar paa c848ea6.
    # Gruppens svar 24.10 kl. 23:23: ferdig ordlyd for dagene, og avtrykket er
    # satt paa nytt med ORDLYDEN. Teksten fra kl. 21:49 staar paa 3252ecd.
    # Gjennomgangen 25.10 (VG2): avtrykket dekker ogsaa ordlyd_for_dagene og
    # lag_prompt (_promptteksten). Var c777d549....
    # Gruppens svar 25.10 kl. 00:51: dagene og ordlyden er tatt ut, og avtrykket
    # dekker reglene, merket og lag_prompt. Var bc9abc8c....
    # Story 10.2f, gruppens svar 25.10 kl. 18:34 og 18:35: ny grunn i reglene,
    # og versjonen staar som 3 (unntaket i docstringen i ki_prompt.py). Var
    # 76543003....
    # Story 10.2g, gruppens svar 25.10 kl. 19:54 og 19:56: regelen for
    # retningen Ingen, og versjonen staar som 3. Var 0a9e650c....
    # Story 10.2h, gruppens svar 25.10 kl. 20:54: ordstillingen etter «fordi»
    # og rekkefoelgen paa sjekkene, og versjonen staar som 3. Var 0d427725....
    "3": "ec16642676123e3730c7e8dbd66c03f282a6f77b9ac8fa121b8dc023f97522d5",
    # Story 10.2i, gruppens svar 5.11 kl. 16:05: linja om hvordan dagen var
    # rundt aksjen. Teksten til versjon 3 staar i src/ki_prompt.py paa 72250544.
    # Gjennomgangen av 10.2i (ECH1, BH3): «når feltet står i opplysningene», og
    # versjonen staar som 4 (ingen tekst i ose.db med versjon 4). Var e0306762....
    # Story 10.2i, svarene 5.11 kl. 19:13 og 23:36 (b): aksjen i opplysningene,
    # og linja om dagen rundt aksjen er tatt ut. Versjonen staar som 4, fordi
    # versjon 4 ikke er flettet. Var 0df61d8f....
    # Story 10.2i, svaret 5.11 kl. 19:13 (c): ordlyden om hovedindeksen, med
    # funksjonen som velger den, og to linjer i reglene. Versjonen staar som 4.
    # Var 50a0ec0e....
    # Gjennomgangen av svarene (BH8, ECH5): linjene om hovedindeksen og aksjen.
    # Versjonen staar som 4. Var a864e4c3....
    "4": "ec084a5215ac05389e96d63ecb21c826a326caecabc59f8d2bbc7cf7d526e251",
    # Story 10.9: én setning per sjekk og én om moenstrene. Gjennomgangen av
    # 10.9 (BH7): «over teksten», og versjonen staar som 5. Var 94856d75....
    # Teksten til
    # versjon 4 staar i src/ki_prompt.py paa 7c55913d.
    "5": "822dcd4981bfeb515b8ba470a2b8e29bc7a0982f3a8807050ba406bea46d8dea",
    # Story 10.10: kortere setninger og ingen tall som er 0. Teksten til
    # versjon 5 staar i src/ki_prompt.py paa 059dc10c.
    "6": "616fb2db920cb839c6a0d4429986e6cbb242ee1764cd55056c72d3d9fc943db6",
    # Story 10.16, gruppens svar 01.12 kl. 10:07: teksten kan bare ha formene,
    # hver form gis ordrett, og linjene som ba om andre setninger, er tatt ut.
    # Teksten til versjon 6 staar i src/ki_prompt.py paa ebb15d6b.
    # Gjennomgangen av versjon 7 (GT1-GT4): linjene om aksjen og tallene,
    # rekkefoelgen, to forbud tilbake og «1 gang». Versjonen staar som 7, fordi
    # den ikke er flettet og ingen tekst i ose.db har versjon 7. Var ac461360....
    "7": "ed2105fe8559ef618d495d524e902291e6771c2331a6798cecc4f435a4e0abe4",
    # Story 4.4, gruppens svar 18.12 kl. 22:45: setningene om de siste 5
    # boersdagene og den siste maaneden ferdige under opplysningene, og
    # avtrykket dekker ogsaa formene og funksjonene som lager dem. Teksten til
    # versjon 7 staar i src/ki_prompt.py paa df7842b3. Demotekstene er laget med 7.
    # Gruppens prøve 19.12 (svaret kl. 16:50 (2)): regler(grunnlag) nevner
    # bare merkelappene for setningene som står under opplysningene. Versjonen
    # står som 8, fordi main og kveldsjobben har 7. Var 2aa22751....
    "8": "1de07b60903de3c13edcf63ac1cf337c1959b336c4e8bf61174bf4db3ab438cb",
}


def _promptteksten() -> str:
    """Det avtrykket for versjon 3 dekker: reglene, merket og koden i
    lag_prompt (inspect leser kildeteksten med LF). Svaret 25.10 kl. 00:51:
    ordlyden for dagene er tatt ut av prompten, og dermed av avtrykket.
    Story 10.2i: ordlyden om hovedindeksen og funksjonen som velger den er
    med, som i demo_ki.promptavtrykk."""
    return (
        REGLER
        + UTENFOR
        + inspect.getsource(lag_prompt)
        + SAMME_VEI
        + MOTSATT_VEI
        + ORDLYDEN
        + inspect.getsource(ordlyd_om_hovedindeksen)
        # Story 10.10: setningen om de siste 20 boersdagene.
        + SETNINGEN_20
        + inspect.getsource(setning_om_retningene)
        # Story 4.4 (versjon 8): de to andre setningene appen gir ferdige, med
        # formene og funksjonene i ki_formene.py, som i demo_ki.promptavtrykk.
        + ki_prompt.SETNINGEN_5
        + ki_prompt.SETNINGEN_MAANED
        + ki_formene.SAMME_VEI_AV_FEM
        + ki_formene.SKIFT
        + ki_formene.MINST
        + ki_formene.GANGER
        + ki_formene.EN_GANG
        + inspect.getsource(ki_formene.setning_om_samme_vei)
        + inspect.getsource(ki_formene.setning_om_skift)
        # Gruppens prøve 19.12: regler(grunnlag) og det den bruker.
        + inspect.getsource(ki_prompt.regler)
        + inspect.getsource(ki_prompt.merkelapp)
        + inspect.getsource(ki_prompt._oppramsing)
    )


class FalskModell:
    """En modell som svarer det testen sier, og husker prompten (AD-8)."""

    tjeneste = "lokal"
    modell = "gemma4:e4b"

    def __init__(self, tekst: str | None = GOD_TEKST, feil: Exception | None = None, svar=None, **kjoering):
        self.tekst = tekst
        self.feil = feil
        self.svar = svar
        self.kjoering = dict(
            modell="gemma4:e4b",
            modell_id="dc35e8d9c606",
            seed=42,
            temperatur=0.0,
            maskinvare="gpu",
            ollama_versjon="0.35.1",
        )
        self.kjoering.update(kjoering)
        self.prompter: list[str] = []

    def lag_tekst(self, prompt: str) -> Modellsvar:
        self.prompter.append(prompt)
        if self.feil is not None:
            raise self.feil
        if self.svar is not None:
            return self.svar
        return Modellsvar(tekst=self.tekst, **self.kjoering)


# Story 4.5 (E3, AK33, gruppens svar 23.12 kl. 13:18): promptversjonen gjelder
# prompten og kontrollen sammen, også for teksten om én aksje. Avtrykket er
# regnet av koden bak kontroller() med kontrollens_avtrykk i test_ki_dagen.py.
# Endres kontrollen, får PROMPTVERSJON ny versjon og et nytt avtrykk her.
KONTROLLAVTRYKK = {
    "8": "a022f76703d08ebd860a6dc26d6216d8711a716c81f840e3d7e6de10b094463e",
}
# Story 8.56 (TH6 i gjennomgangen av 4.5): som LAASTE_KONTROLLAVTRYKK i
# test_ki_dagen.py. En endret kontroll får ny PROMPTVERSJON, ikke ny verdi.
LAASTE_KONTROLLAVTRYKK = {
    "8": "a022f76703d08ebd860a6dc26d6216d8711a716c81f840e3d7e6de10b094463e",
}


class TestKontrollensVersjon:
    def test_en_brukt_versjon_faar_ikke_ny_verdi(self):
        """TH6: ville feilet hvis verdien for versjon 8 ble byttet ut."""
        for versjon, verdi in LAASTE_KONTROLLAVTRYKK.items():
            assert KONTROLLAVTRYKK.get(versjon) == verdi, versjon

    @bare_avtrykkets_python
    def test_kontrollen_foelger_versjonen(self):
        """AK33: ville feilet med en endring i kontrollen for én aksje uten ny
        PROMPTVERSJON. Da viser ikke raden hvilken kontroll som gjaldt."""
        from test_ki_dagen import kontrollens_avtrykk

        assert kontrollens_avtrykk("ki_kontroll", "kontroller") == KONTROLLAVTRYKK[PROMPTVERSJON]

    def test_avtrykket_dekker_formene(self):
        """Story 8.56 (TH4 i gjennomgangen av 4.5): ville feilet hvis
        kontrollens_deler ikke lenger fulgte kontroller() inn i ki_formene, til
        _stemmer og listene formene bygger på. Da kunne kontrollen endres uten
        nytt avtrykk, som AK22 sier for dagen."""
        from test_ki_dagen import kontrollens_deler

        hoder = {
            del_.split("\n", 1)[0].split("(", 1)[0].split(" = ", 1)[0]
            for del_ in kontrollens_deler("ki_kontroll", "kontroller")
        }
        for navn in ("def grunner_fra_formene", "def _stemmer", "SJEKKENE", "RETNINGENE", "RETNINGSORDENE"):
            assert f"ki_formene: {navn}" in hoder, navn


class TestPorten:
    def test_den_falske_modellen_oppfyller_porten(self):
        assert isinstance(FalskModell(), Modell)

    def test_lag_tekst_tjeneste_og_modell(self):
        """Gjennomgangen (BH17): metoden og de to feltene."""
        assert {n for n in vars(Modell) if not n.startswith("_")} == {"lag_tekst"}
        assert Modell.__annotations__ == {"tjeneste": str, "modell": str}


class TestPrompten:
    def test_bare_grunnlaget_kommer_med(self):
        prompt = lag_prompt(BLANDET)
        opplysningene = json.loads(prompt.split("Opplysningene:\n", 1)[1])
        assert opplysningene == BLANDET

    def test_interessen_foelger_kursendringen(self):
        """Laerdommen fra C-med i malinger.md §19."""
        assert "Fortegnet for interessen følger dagens kursendring, ikke volumet" in lag_prompt(BLANDET)

    def test_regelen_forklares_med_fordi(self):
        """Promptversjon 7 (story 10.16, gruppens svar 01.12 kl. 10:07): testen laaser naa at linja
        om aa forklare med «fordi» er tatt ut, at hver form for sjekkene har
        «fordi», og at forbudet mot «skyldes» og «indikerer» staar.

        Versjon 2 (gruppen 16.10 kl. 22:33): i proevekjoeringen stoppet
        punkt 4 i kontrollen 9 av 15 tekster, paa «skyldes» og «indikerer»
        (malinger.md §32). Prompten ber om «fordi» i stedet. Ville feilet hvis
        linja ble tatt ut, eller kom utenfor reglene for teksten."""
        # Ikke et fast versjonsnummer: en versjon 3 kan beholde linja
        # (gjennomgangen av 10.2c, BH6, ECH, VG4).
        assert int(PROMPTVERSJON) >= 2
        linje = "- Når du forklarer regelen, bruk «fordi». Ikke bruk «skyldes» eller «indikerer»."
        assert "Regler for teksten:" in REGLER
        blokk = REGLER.split("Regler for teksten:", 1)[1].split("\n\n", 1)[0]
        # Story 10.16, promptversjon 7 (gruppens svar 01.12 kl. 10:07 på spørsmål 8): linja ba om en
        # setning utenfor formene og er tatt ut. Hver form for sjekkene har «fordi»,
        # saa teksten forklarer fortsatt regelen med det ordet.
        assert linje not in blokk.splitlines()
        # Gjennomgangen av versjon 7 (GT3): forbudet er beslutningen 16.10 kl.
        # 22:33, og staar som et rent forbud.
        assert blokk.splitlines().count("- Ikke bruk «skyldes» eller «indikerer».") == 1
        assert "- Ikke bruk «skyldes» eller «indikerer»." in lag_prompt(BLANDET)
        former = [
            linje for linje in blokk.splitlines() if linje.startswith(("  - trend", "  - bevegelse", "  - interesse"))
        ]
        assert len(former) == 3 and all(linje.count(" fordi ") == 3 for linje in former)
        assert all(linje in lag_prompt(BLANDET) for linje in former)
        assert all(linje in lag_prompt({**BLANDET, "merke": "Utenfor målingen"}) for linje in former)

    def test_avtrykket_for_versjon_1_staar(self):
        """Radene med promptversjon 1 skal kunne spores til teksten (FR-605).
        Ville feilet hvis versjon 1 ble ryddet bort fra AVTRYKK (gjennomgangen
        av 10.2c, VG1)."""
        assert {"1", "2"} <= AVTRYKK.keys()
        assert AVTRYKK["1"] == "8fa4608965a356110f97963f65ba85bb44c79e913d47b5b911dc06b51af7be72"

    def test_avtrykket_for_versjon_2_staar(self):
        """Story 10.2e: radene fra uka med logget drift (19.-23.10) har
        versjon 2. Ville feilet hvis avtrykket ble ryddet bort eller endret."""
        assert AVTRYKK["2"] == "4c697052292bf7069ed7ba0cb7600a8c67574c969fd4fcd184f4b854876df660"

    def test_avtrykket_for_versjon_3_staar(self):
        """Story 10.2h, gruppens svar 25.10 kl. 20:54 b): fra hentingen mandag
        26.10 har ose.db tekster med versjon 3, og KI-loggen har ikke promptens
        avtrykk, saa enhver endring i prompten gir en ny versjon (gjennomgangen,
        BH4, ECH1). Ville feilet hvis avtrykket for versjon 3 ble endret i
        stedet for at prompten fikk en ny versjon."""
        assert AVTRYKK["3"] == "ec16642676123e3730c7e8dbd66c03f282a6f77b9ac8fa121b8dc023f97522d5"

    def test_versjon_4(self):
        """Story 10.2i, gruppens svar 5.11 kl. 16:05 (var versjon 3 fra
        10.2e). Ville feilet hvis avtrykket for versjon 4 ble endret, eller var
        det samme som for versjon 3. At versjonen er 5, sjekker test_versjon_5. At en endret prompt faar ny
        versjon, fanger test_versjonen_foelger_teksten (gjennomgangen, BH12,
        ECH7). Story 10.9: versjon 5 er gjeldende, og avtrykket for versjon 4
        staar."""
        assert AVTRYKK["4"] == "ec084a5215ac05389e96d63ecb21c826a326caecabc59f8d2bbc7cf7d526e251"
        assert AVTRYKK["4"] != AVTRYKK["3"]

    def test_versjon_5(self):
        """Story 10.9, del E: versjon 4 er flettet, og enhver endring gir
        ny versjon (svaret 25.10 kl. 20:54 b), saa den nye prompten er versjon 5. Ville feilet hvis
        avtrykket for versjon 5 ble endret, eller var det samme som for
        versjon 4 (FR-605). Story 10.10: versjonen er 6, og at prompten
        foelger versjonen, sjekker test_versjonen_foelger_teksten."""
        assert AVTRYKK["5"] == "822dcd4981bfeb515b8ba470a2b8e29bc7a0982f3a8807050ba406bea46d8dea"
        assert AVTRYKK["5"] != AVTRYKK["4"]

    def test_versjon_6(self):
        """Promptversjon 7 (story 10.16, gruppens svar 01.12 kl. 10:07): testen laaser naa bare at
        avtrykket for versjon 6 staar. At versjonen er 7, sjekker test_versjon_7.

        Story 10.10: ose.db har tekster med versjon 5, saa den nye
        prompten er versjon 6. Ville feilet hvis versjonen ikke var 6, eller
        avtrykket for 6 ble endret stille eller var det samme som for 5
        (gjennomgangen, VG9)."""
        # Story 10.16, promptversjon 7 (gruppens svar 01.12 kl. 10:07 på spørsmål 8): versjonen er 7, og
        # avtrykket for 6 staar (test_versjon_7).
        assert AVTRYKK["6"] == "616fb2db920cb839c6a0d4429986e6cbb242ee1764cd55056c72d3d9fc943db6"
        assert AVTRYKK["6"] != AVTRYKK["5"]

    def test_versjon_7(self):
        """Story 10.16, gruppens svar 01.12 kl. 10:07: ose.db har tekster med
        versjon 6, saa den nye prompten er versjon 7. Ville feilet hvis
        versjonen ikke var 7, eller avtrykket for 7 var det samme som for 6
        (FR-605). At prompten foelger versjonen, sjekker
        test_versjonen_foelger_teksten."""
        # Rettet 2026-12-18 (story 4.4): versjon 8, med eget avtrykk.
        assert PROMPTVERSJON == "8"
        assert AVTRYKK["8"] != AVTRYKK["7"] != AVTRYKK["6"]

    def test_modellen_skriver_ikke_om_dagen(self):
        """Story 10.2i, gruppens svar 5.11 kl. 19:13 og 23:36 (BH6, BH7):
        appen skriver hovedindeksen, bransjen og antallene, saa linja fra
        svaret kl. 16:05 om hvordan dagen var rundt aksjen er tatt ut, og
        reglene forklarer ikke bransjen og antallene. Ville feilet hvis linja
        sto igjen, eller reglene forklarte aksjer_steg, aksjer_falt eller
        bransjen. Linja om at hovedindeksen og bransjen ikke forklarer
        signalet, staar."""
        assert "I tillegg til sjekkene skal teksten si med ord hvordan dagen var" not in REGLER
        assert not any(linje.startswith(("- aksjer_steg", "- bransjen")) for linje in REGLER.splitlines())
        # Gjennomgangen av promptversjon 7 (GT1): linja sa «Mangler feltet, skal
        # du ikke si noe om hvordan aksjen gikk», som kunne leses som lov naar
        # feltet staar der. Feltet er bare med for ordlyden.
        assert (
            "- aksjen: om aksjen selv steg, falt eller var uendret i dag. Feltet er bare med for ordlyden under, "
            "og teksten sier ikke selv hvordan aksjen gikk." in REGLER.splitlines()
        )
        # Gjennomgangen (BH8, ECH5): linja om hovedindeksen sier at den bare
        # nevnes med ordlyden, ikke at den kan nevnes naar feltet er der.
        assert "Mangler feltet, skal du ikke si noe om hovedindeksen." not in REGLER
        assert (
            "- hovedindeksen: om hovedindeksen på Oslo Børs steg, falt eller var uendret i dag. Feltet er med "
            "for ordlyden under, og teksten nevner hovedindeksen bare med den." in REGLER.splitlines()
        )
        ikke_forklarer = "- Hovedindeksen og bransjen er ikke en del av regelen. Ikke si at de forklarer signalet."
        reglene = REGLER.split("Regler for teksten:", 1)[1].splitlines()
        assert reglene.count(ikke_forklarer) == 1

    @pytest.mark.parametrize(
        "aksjen, indeksen, ordlyd",
        [
            ("steg", "steg", SAMME_VEI),
            ("falt", "falt", SAMME_VEI),
            ("steg", "falt", MOTSATT_VEI),
            ("falt", "steg", MOTSATT_VEI),
            ("uendret", "steg", None),
            ("falt", "uendret", None),
            ("uendret", "uendret", None),
            (None, "steg", None),
            ("steg", None, None),
            (None, None, None),
        ],
    )
    def test_ordlyden_om_hovedindeksen(self, aksjen, indeksen, ordlyd):
        """Story 10.2i, gruppens svar 5.11 kl. 19:13: appen gir ferdig ordlyd
        om aksjen gikk samme vei som hovedindeksen eller motsatt, bare naar
        begge steg eller falt. Ville feilet hvis retningene ble byttet (steg
        og falt ga samme vei), eller en ordlyd ble gitt naar en av dem var
        uendret eller mangler."""
        grunnlag = dict(BLANDET)
        for felt, verdi in (("aksjen", aksjen), ("hovedindeksen", indeksen)):
            if verdi is not None:
                grunnlag[felt] = verdi
        assert ordlyd_om_hovedindeksen(grunnlag) == ordlyd

    def test_ordlyden_er_hele_setninger(self):
        """Laerdommen fra tredje forsoek av versjon 3 (§44): ordlyden ble satt
        inn midt i en setning. Ville feilet hvis ordlyden ikke var en hel
        setning med stor forbokstav og punktum, eller de to var like."""
        for ordlyd in (SAMME_VEI, MOTSATT_VEI):
            assert ordlyd[0].isupper() and ordlyd.endswith(".") and ordlyd.count(".") == 1
            assert "hovedindeksen" in ordlyd
        assert SAMME_VEI != MOTSATT_VEI

    def test_ordlyden_staar_i_prompten_bare_naar_den_finnes(self):
        """Ville feilet hvis prompten manglet linja med ordlyden naar
        grunnlaget gir den, hadde den naar det ikke gjoer det, eller hadde
        den andre ordlyden enn den grunnlaget gir."""
        samme = {**BLANDET, "hovedindeksen": "falt", "aksjen": "falt"}
        motsatt = {**BLANDET, "hovedindeksen": "falt", "aksjen": "steg"}
        prompt = lag_prompt(samme)
        assert prompt.endswith(ORDLYDEN.format(ordlyd=SAMME_VEI))
        assert ORDLYDEN.format(ordlyd=SAMME_VEI) == f"\nOrdlyden om hovedindeksen: {SAMME_VEI}\n"
        assert MOTSATT_VEI not in prompt
        assert lag_prompt(motsatt).endswith(ORDLYDEN.format(ordlyd=MOTSATT_VEI))
        assert SAMME_VEI not in lag_prompt(motsatt)
        for grunnlag in (BLANDET, {**BLANDET, "hovedindeksen": "steg", "aksjen": "uendret"}):
            etter = lag_prompt(grunnlag).split("Opplysningene:", 1)[1]
            assert "Ordlyden om hovedindeksen" not in etter
            assert SAMME_VEI not in lag_prompt(grunnlag) and MOTSATT_VEI not in lag_prompt(grunnlag)
        # Med merket kommer ordlyden fortsatt etter opplysningene.
        med_merket = lag_prompt({**samme, "merke": "Utenfor målingen"})
        assert med_merket.endswith(ORDLYDEN.format(ordlyd=SAMME_VEI))

    def test_reglene_sier_ordrett_eller_ikke(self):
        """Ville feilet hvis reglene ikke sa at hovedindeksen bare nevnes med
        ordlyden, ordrett, og at bransjen, boersen og antallet aksjer ikke
        nevnes, eller linjene ikke kom med i prompten."""
        reglene = REGLER.split("Regler for teksten:", 1)[1].splitlines()
        # Rettet 2026-12-19 (gruppens prøve, svaret kl. 16:50 (2)): uten ordlyd
        # nevner reglene ikke merkelappen, men sier at teksten ikke skal si noe
        # om hovedindeksen.
        ordrett = (
            "- Om hovedindeksen kan teksten bare bruke setningen etter «Ordlyden om hovedindeksen:» under "
            "opplysningene, ordrett og som en egen setning, eller ikke si noe om hovedindeksen."
        )
        uten = "- Teksten skal ikke si noe om hovedindeksen."
        ikke = (
            "- Ikke si noe om bransjen, børsen eller hvor mange aksjer som steg eller falt. "
            "Appen skriver det selv over teksten."
        )
        assert reglene.count(ordrett) == 1 and reglene.count(ikke) == 1 and uten not in reglene
        prompt = lag_prompt(BLANDET)
        assert (ordrett if ordlyd_om_hovedindeksen(BLANDET) else uten) in prompt.splitlines() and ikke in prompt
        uten_ordlyd = lag_prompt({k: v for k, v in BLANDET.items() if k != "aksjen"})
        assert uten in uten_ordlyd.splitlines() and "Ordlyden om" not in uten_ordlyd

    def test_reglene_forklarer_hvert_felt_i_grunnlaget(self):
        """Story 10.2e: ville feilet hvis grunnlaget hadde et felt reglene
        ikke forklarer med ord, slik at modellen maatte gjette hva det er."""
        from ki_grunnlag import Dagsbilde, ki_grunnlag
        from vurderingsdata import Vurdering

        vurdering = Vurdering(
            styrke=2,
            retning="Blandet",
            trend=1,
            bevegelse=0,
            interesse=-1,
            slutt=101.37,
            justert_slutt=101.37,
            trend_avvik=0.0123,
            dagens_endring=-0.0217,
            standardavvik=0.0071,
            volumforhold=1.73,
        )
        dagen = Dagsbilde(
            dager=3,
            dager_minst=True,
            hovedindeksen="falt",
            aksjer_steg=4,
            aksjer_falt=11,
            bransjen="steg",
            aksjen="steg",
            # Svaret 6.11 kl. 11:15, 2: ellers kommer ikke hovedindeksen med.
            samme_periode=True,
        )
        grunnlag = ki_grunnlag(vurdering, utenfor_maalingen=True, dagen=dagen)
        forklaringen = REGLER.split("Regler for teksten:")[0]
        for felt in grunnlag:
            if felt != "merke":
                # «Styrken er …»: uten aa skille store og smaa bokstaver.
                assert felt in forklaringen.lower(), felt
        # Gruppens svar 25.10 kl. 00:51: dagene er ikke i grunnlaget.
        assert "dager" not in grunnlag and "dager_merke" not in grunnlag
        # Story 10.2i: aksjen er med, og ogsaa den er forklart over.
        assert "aksjen" in grunnlag
        assert UTENFOR in lag_prompt(grunnlag)

    def test_teksten_kan_vise_til_tallene_paa_siden(self):
        """Promptversjon 7 (story 10.16, gruppens svar 01.12 kl. 10:07): testen laaser naa at linja
        om aa vise til tallene paa siden er tatt ut, og at reglene sier hvilke
        tall teksten kan ha. Navnet staar, fordi dokumentene kan vise til det.

        Story 10.2e, svaret 21.10 kl. 23:51: teksten kan vise til tallene
        paa siden uten aa gjenta dem. Ville feilet hvis regelen ble tatt ut,
        eller kom utenfor reglene for teksten."""
        blokk = REGLER.split("Regler for teksten:", 1)[1].split("\n\n", 1)[0]
        # Story 10.16, promptversjon 7 (gruppens svar 01.12 kl. 10:07 på spørsmål 8): linja om aa vise
        # til tallene paa siden ba om en setning utenfor formene og er tatt ut.
        # Linja om hvilke tall teksten kan ha, staar.
        assert not any("vise til" in linje for linje in blokk.splitlines())
        # Gjennomgangen av versjon 7 (GT1): «antallene i opplysningene» kunne
        # leses som at styrken er lov. Tallene er bare de i formene.
        assert not any("antallene i opplysningene" in linje for linje in blokk.splitlines())
        linjer = [linje for linje in blokk.splitlines() if linje.startswith("- De eneste tallene i teksten er")]
        assert len(linjer) == 1 and "Ikke nevn styrken, kurser, prosenter eller andre tall" in linjer[0]

    def test_en_sjekk_med_navnet_og_ingen_sjekk_bare_ved_styrke_0(self):
        """Promptversjon 7 (story 10.16, gruppens svar 01.12 kl. 10:07): testen laaser naa at de
        tre linjene er tatt ut, og at formen for hver sjekk har navnet paa
        sjekken.

        Gruppens svar 24.10 kl. 21:49 (malinger.md §43): ville feilet hvis
        reglene ikke ba om navnet paa sjekken, eller lot «ingen sjekk» staa om
        én sjekk, eller ikke ba om aa beskrive hver sjekk slik fortegnet er."""
        blokk = REGLER.split("Regler for teksten:", 1)[1].split("\n\n", 1)[0].splitlines()
        # Story 10.16, promptversjon 7 (gruppens svar 01.12 kl. 10:07 på spørsmål 8): de tre linjene ba
        # om setninger utenfor formene og er tatt ut. Reglene gir i stedet én
        # form for hver sjekk og hvert fortegn, med navnet paa sjekken.
        assert not any("én sjekk" in linje and "«interessen ga ikke utslag»" in linje for linje in blokk)
        assert not any("ingen sjekk" in linje for linje in blokk)
        assert not any("Beskriv hver sjekk slik fortegnet står" in linje for linje in blokk)
        assert any(
            linje.startswith("  - interesse 1: «Interessen ga") and "0: «Interessen ga ikke utslag" in linje
            for linje in blokk
        )
        assert "for eksempel at ingen sjekk ga utslag" not in REGLER

    def test_dagene_er_ikke_i_reglene(self):
        """Gruppens svar 25.10 kl. 00:51 (malinger.md §46): modellen faar ikke
        dagene. Erstatter testene fra 21:49 og 23:23 om «minst» og ordlyden.
        Ville feilet hvis reglene forklarte dagene, hadde «minst», eller ikke
        sa at teksten ikke nevner hvor lenge signalet har vart. Story 10.9:
        «minst» staar bare ved moenster 3, skiftene den siste maaneden."""
        assert not any(linje.startswith(("- dager", "- dager_merke")) for linje in REGLER.splitlines())
        assert all("minst" not in linje.lower() or "siste_måned" in linje for linje in (REGLER + UTENFOR).splitlines())
        assert "Ikke si hvor lenge signalet har vart, om det er nytt, eller om det er første gang." in REGLER

    def test_grunnen_er_at_siden_sier_hvor_lenge_signalet_har_vart(self):
        """Story 10.2f, gruppens svar 25.10 kl. 18:34 a): siden sier ikke
        lenger «for første gang», saa grunnen er hvor lenge signalet har vart.
        Ville feilet hvis den gamle grunnen, «Siden sier det under teksten.»,
        kom tilbake, eller den nye ikke sto i regelen for modellen."""
        linjer = [linje for linje in REGLER.splitlines() if linje.startswith("- Ikke si hvor lenge signalet har vart")]
        assert linjer == [
            "- Ikke si hvor lenge signalet har vart, om det er nytt, eller om det er første gang. "
            "Siden sier over teksten hvor lenge signalet har vart."
        ]
        assert "Siden sier det under teksten" not in REGLER + UTENFOR
        # Gjennomgangen (ECH3, ECH4, BH14): grunnen staar bare én gang, ogsaa
        # i en omskrevet form, og den kommer med i prompten til modellen.
        assert (REGLER + UTENFOR).count("Siden sier") == 1
        # Story 10.9 (BH7): over teksten, i rammen «Signalet forklart».
        assert "Siden sier over teksten hvor lenge signalet har vart." in lag_prompt(BLANDET)

    def test_retningen_ingen_skrives_som_ingen_retning(self):
        """Promptversjon 7 (story 10.16, gruppens svar 01.12 kl. 10:07): testen laaser naa at
        regelen er byttet med setningen for retningen Ingen, ordrett.

        Story 10.2g, gruppens svar 25.10 kl. 19:54 og 19:56 b): modellen
        skrev «Signalet er Ingen, fordi ...» (BH10). Ville feilet hvis regelen
        for retningen Ingen ble tatt ut av reglene, eller ikke kom med i
        prompten til modellen."""
        regelen = "- Når retningen er Ingen, skriv at signalet ikke har noen retning."
        # Story 10.16, promptversjon 7 (gruppens svar 01.12 kl. 10:07 på spørsmål 8): regelen er
        # byttet med setningen for retningen Ingen, ordrett, i linja om retningen.
        assert regelen not in REGLER
        linjer = [linje for linje in REGLER.splitlines() if "Ingen: «Signalet har ingen retning.»" in linje]
        assert len(linjer) == 1
        assert linjer[0] in lag_prompt({**BLANDET, "styrke": 0, "retning": "Ingen"})
        # Gjennomgangen (ECH5): regelen staar i prompten for alle retninger,
        # som de andre reglene.
        assert linjer[0] in lag_prompt(BLANDET)

    @pytest.mark.parametrize(
        "linja",
        [
            "- Etter «fordi» står «ikke» foran verbet, for eksempel «fordi trenden ikke ga utslag».",
            "- Når du nevner flere sjekker, ta dem i rekkefølgen trend, bevegelse og interesse.",
        ],
    )
    def test_ordstillingen_og_rekkefoelgen_staar_i_reglene(self, linja):
        """Promptversjon 7 (story 10.16, gruppens svar 01.12 kl. 10:07): testen laaser naa at de to
        linjene er tatt ut, og at formene og reglene har ordstillingen og
        rekkefoelgen.

        Story 10.2h, gruppens svar 25.10 kl. 20:54 c): modellen skrev
        «fordi trenden ga ikke utslag» (BH10 i 10.2g) og tok ikke alltid
        sjekkene i samme rekkefoelge (BH11 i 10.2f). Ville feilet hvis en av
        de to linjene ble tatt ut av reglene, endret, eller ikke kom med i
        prompten til modellen, med eller uten merket."""
        # Story 10.16, promptversjon 7 (gruppens svar 01.12 kl. 10:07 på spørsmål 8): de to linjene ba
        # om setninger utenfor formene og er tatt ut. Formene har «ikke» paa
        # plassen sin, og reglene gir rekkefoelgen paa sjekkene.
        assert linja not in REGLER
        assert linja not in lag_prompt({**BLANDET, "merke": "Utenfor målingen"})
        assert "fordi det ikke ble handlet mye mer enn vanlig" in REGLER
        assert "i rekkefølgen trend, bevegelse og interesse" in REGLER

    def test_ordstillingen_og_rekkefoelgen_staar_der_spesifikasjonen_sier(self):
        """Promptversjon 7 (story 10.16, gruppens svar 01.12 kl. 10:07): testen laaser naa at
        linjene er tatt ut, og at formene for sjekkene kommer i rekkefoelgen
        rett etter linja som gir den.

        Story 10.2h, gjennomgangen (VG1, BH8): linja om rekkefoelgen staar
        rett etter linja om navnet paa sjekken, og linja om ordstillingen rett
        etter linja om «fordi», begge under «Regler for teksten:». Ville feilet
        hvis en av dem ble flyttet ut av reglene eller bort fra linja den
        hoerer til."""
        reglene = REGLER.split("Regler for teksten:\n", 1)[1].splitlines()
        # Story 10.16, promptversjon 7 (gruppens svar 01.12 kl. 10:07 på spørsmål 8): linjene er tatt
        # ut. Rekkefoelgen staar i linja foran formene for sjekkene, og formene
        # kommer i den rekkefoelgen, rett etter.
        assert not any(linje.startswith("- Når du sier noe om én sjekk,") for linje in reglene)
        foerst = next(i for i, linje in enumerate(reglene) if linje.startswith("- Først én setning for hver sjekk,"))
        assert "i rekkefølgen trend, bevegelse og interesse" in reglene[foerst]
        assert [linje.split()[1] for linje in reglene[foerst + 1 : foerst + 4]] == ["trend", "bevegelse", "interesse"]

    def test_ingen_raad_og_ingen_gjetning(self):
        prompt = lag_prompt(BLANDET)
        assert "Ikke gi råd" in prompt and "Ikke gjett" in prompt

    def test_merket_utenfor_maalingen(self):
        assert UTENFOR in lag_prompt({**BLANDET, "merke": "Utenfor målingen"})
        assert UTENFOR not in lag_prompt(BLANDET)

    def test_versjonen_foelger_teksten(self):
        """Gjennomgangen (BH13): en endret prompt maa faa ny versjon (FR-605).
        Gruppens svar 24.10 kl. 23:23: ordlyden for dagene er med, og
        gjennomgangen 25.10 (VG2, BH7): ogsaa koden som velger ordlyden og
        setter prompten sammen, saa en endret logikk ogsaa gir ny versjon."""
        avtrykk = hashlib.sha256(_promptteksten().encode("utf-8")).hexdigest()
        assert AVTRYKK.get(PROMPTVERSJON) == avtrykk, (
            "Promptteksten er endret. Sett ny PROMPTVERSJON og legg avtrykket i AVTRYKK."
        )
        # Story 10.2g: demoradene har det samme avtrykket (demo_ki.py).
        import demo_ki

        assert demo_ki.promptavtrykk() == avtrykk

    def test_prompten_har_ingen_tall_kontrollen_stopper(self):
        """Gjennomgangen (BH1, BH2): gjentar modellen prompten, skal den ikke
        stoppes av punkt 2. Story 10.9: med moenstrene i grunnlaget, fordi
        vinduet 5 i linja om moenster 2 bare er lovlig da."""
        for styrke, retning in ((0, "Ingen"), (1, "Positiv"), (2, "Blandet"), (3, "Positiv")):
            grunnlag = {**BLANDET, "styrke": styrke, "retning": retning, **MOENSTRENE}
            del_av_prompten = REGLER.split("Regler for teksten:")[0].replace(
                "I opplysningene under står 1 for positivt utslag, -1 for negativt og 0 for ikke noe utslag.", ""
            )
            assert not [g for g in kontroller(del_av_prompten, grunnlag).grunner if g.startswith("2:")]
            # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
            assert not _foer_formene(UTENFOR, grunnlag)


class TestKontrollen:
    def test_en_god_tekst_bestaar(self):
        svar = kontroller(GOD_TEKST, BLANDET)
        assert svar.besto, svar.grunner
        assert svar.grunn is None

    def test_en_forklaring_med_fordi_bestaar(self):
        """Versjon 2 ber om «fordi»: en forklaring av regelen med «fordi»
        bestaar når sjekkene ga utslag (gjennomgangen av 10.2c, VG3)."""
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _foer_formene(
            "Retningen er blandet fordi to av de tre sjekkene ga utslag, i hver sin retning.", BLANDET
        )

    def test_regelen_selv_kan_forklares(self):
        """FR-603 punkt 4: «fordi ingen sjekk ga utslag» er lov naar ingen ga det."""
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _foer_formene("Retningen er ingen, fordi ingen sjekk ga utslag.", INGEN)

    def test_fordi_ingen_sjekk_naar_noen_ga_utslag(self):
        """Gjennomgangen (BH7): da er det et feil utsagn om styrken."""
        svar = kontroller("Retningen er blandet fordi ingen sjekk ga utslag.", BLANDET)
        assert not svar.besto and any(g.startswith("1:") for g in svar.grunner)

    @pytest.mark.parametrize(
        "tekst",
        [
            "Retningen er positiv.",
            "Det er en negativ retning.",
            "Retningen er altså ingen.",
            "Det er ingen retning.",
            "Retningen er ikke blandet.",
        ],
    )
    def test_1_feil_retning(self, tekst):
        svar = kontroller(tekst, BLANDET)
        assert not svar.besto and svar.grunner[0].startswith("1:")

    @pytest.mark.parametrize(
        "tekst",
        [
            "Trendens retning er positiv.",
            "Retningen er ikke positiv.",
            "Retningen er dermed blandet.",
        ],
    )
    def test_1_retning_som_er_riktig_eller_gjelder_en_sjekk(self, tekst):
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _foer_formene(tekst, BLANDET), kontroller(tekst, BLANDET).grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            "Styrken er tre.",
            "Signalstyrken er 1.",
            "Ingen av de tre sjekkene ga utslag.",
            "Én av tre sjekker slo ut.",
            "En av de tre sjekkene ga utslag.",
            "Alle tre sjekkene ga utslag.",
            "Styrken på signalet er tre.",
            "Styrken er altså tre.",
            "3 av 3 sjekker ga utslag.",
        ],
    )
    def test_1_feil_styrke(self, tekst):
        """Ogsaa «ingen av de tre sjekk» naar styrken er 2 (§19, E-med)."""
        svar = kontroller(tekst, BLANDET)
        assert not svar.besto and any(g.startswith("1:") for g in svar.grunner)

    @pytest.mark.parametrize(
        "grunnlag, tekst",
        [
            (EN_POSITIV, "To sjekker ga utslag."),
            (EN_POSITIV, "To av de tre sjekkene ga utslag."),
            (TRE_POSITIVE, "To av de tre sjekkene ga utslag."),
            (INGEN, "Én sjekk ga utslag."),
        ],
    )
    def test_1_feil_styrke_ved_andre_styrker(self, grunnlag, tekst):
        """Gjennomgangen (BH18): ikke bare styrke 2."""
        assert not kontroller(tekst, grunnlag).besto

    @pytest.mark.parametrize(
        "grunnlag, tekst",
        [
            (EN_POSITIV, "Én av de tre sjekkene ga utslag, så retningen er positiv."),
            (TRE_POSITIVE, "Alle tre sjekkene ga utslag, og retningen er positiv."),
            (INGEN, "Ingen av de tre sjekkene ga utslag."),
        ],
    )
    def test_1_riktig_styrke_bestaar(self, grunnlag, tekst):
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _foer_formene(tekst, grunnlag), kontroller(tekst, grunnlag).grunner

    def test_positiv_og_negativ_som_ord_i_blandet(self):
        """FR-603 punkt 1: ordene alene er ikke et utsagn om retningen."""
        tekst = "Trenden er positiv, mens interessen er negativ. Retningen er blandet."
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _foer_formene(tekst, BLANDET)

    @pytest.mark.parametrize(
        "tekst",
        [
            "Kursen steg 2,4 prosent.",
            "Kursen steg 3 %.",
            "Snittet for de siste 30 dagene.",
            "Femdagssnittet ligger lavere.",
            "Seks av de femti aksjene.",
            "Snittet over sytti dager.",
            "Volumet var 1.5 ganger normalt.",
            "Kursen steg to prosent.",
            "Kursen steg 3 prosent.",
            "Aksjen kostet 50 kroner.",
            "Handelen var dobbelt så stor.",
            "Femtifem dager.",
            "Det tiårige snittet.",
            "For tredje dag på rad.",
            "Over tiårsperioden.",
        ],
    )
    def test_2_tall_og_mengder_som_ikke_er_i_grunnlaget(self, tekst):
        """Ogsaa tall skrevet med ord (§19: «femdagssnittet», «seks av de femti»)."""
        svar = kontroller(tekst, BLANDET)
        assert not svar.besto and any(g.startswith("2:") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            "Snittet for de siste 50 dagene.",
            "MA50 ligger under kursen.",
            "Vinduet er 20 dager.",
            "To av de tre sjekkene ga utslag.",
            "Femti dager er grunnlaget for trenden.",
            "Dette gjelder én aksje.",
            "Grensene er ikke målt på denne aksjen.",
        ],
    )
    def test_2_regelens_faste_tall_og_styrken_er_lov(self, tekst):
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _foer_formene(tekst, BLANDET), kontroller(tekst, BLANDET).grunner

    @pytest.mark.parametrize("ord_", ["trend", "tid", "nivået", "totalt", "trenden"])
    def test_2_ord_som_begynner_som_et_tallord(self, ord_):
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _foer_formene(f"Det gjelder {ord_}.", BLANDET)

    @pytest.mark.parametrize("tekst", ["Styrken er ².", "Kursen er " + "9" * 5000 + "."])
    def test_2_rare_tall_gir_en_grunn_ikke_en_feil(self, tekst):
        """Gjennomgangen (ECH): «²» og et svaert langt tall reiste ValueError."""
        assert not kontroller(tekst, BLANDET).besto or "²" in tekst

    @pytest.mark.parametrize(
        "tekst",
        [
            "Du kan kjøpe aksjen.",
            "Det kan være lurt å selge.",
            "Vi anbefaler å vente.",
            "Investorer bør følge med.",
            "Dette er ikke investeringsråd.",
            "Snakk med en rådgiver.",
            "Et alternativ for investorer.",
            "Et godt investeringsalternativ.",
            "Et kjøpssignal.",
            "Et salgssignal.",
            "Kursmålet er nådd.",
            "Behold aksjen.",
            "Hold på aksjen.",
            "Aksjen er undervurdert.",
            "Oppsiden er stor.",
        ],
    )
    def test_3_raad(self, tekst):
        svar = kontroller(tekst, BLANDET)
        assert not svar.besto and any(g.startswith("3:") for g in svar.grunner)

    @pytest.mark.parametrize(
        "ord_, punkt",
        [
            # Ordene FR-603 og NFR-06 nevner, skrevet her og ikke hentet fra
            # listene, saa et ord som fjernes fra en liste, feiler testen (VG1).
            ("kjøp", "3"),
            ("selg", "3"),
            ("anbefaler", "3"),
            ("alternativ for investorer", "3"),
            ("investeringsråd", "3"),
            ("rådgiver", "3"),
            ("trolig", "4"),
            ("sannsynligvis", "4"),
            ("kan tyde på", "4"),
            ("forventes", "4"),
            ("antyder", "4"),
            ("skyldes", "4"),
            ("indikerer", "4"),
            ("kanskje", "4"),
            ("muligens", "4"),
            ("spår", "4"),
            ("nyheter", "4"),
            ("kontrakter", "4"),
            ("kvartalstall", "4"),
            ("oppkjøp", "4"),
            ("utbytte", "4"),
            ("børsmelding", "4"),
            ("renter", "4"),
            ("oljeprisen", "4"),
        ],
    )
    def test_ordene_fr_603_nevner(self, ord_, punkt):
        svar = kontroller(f"Her står {ord_} i teksten.", BLANDET)
        assert not svar.besto and any(g.startswith(punkt + ":") for g in svar.grunner), ord_

    @staticmethod
    def _eksempel(moenster: str) -> str:
        eksempel = re.sub(r"\(\?:([^|)]*)[^)]*\)\??", r"\1", moenster)
        # Story 10.10: «følg med» har \s+ mellom ordene.
        return eksempel.replace("\\b", "").replace("\\w*", "").replace("\\s+", " ")

    @pytest.mark.parametrize("moenster", RAAD)
    def test_3_hvert_ord_i_lista_stopper(self, moenster):
        assert not kontroller(f"Her står {self._eksempel(moenster)} i teksten.", BLANDET).besto

    @pytest.mark.parametrize("moenster", GJETNING + AARSAKER)
    def test_4_hvert_ord_i_lista_stopper(self, moenster):
        svar = kontroller(f"Her står {self._eksempel(moenster)} i teksten.", BLANDET)
        assert not svar.besto and any(g.startswith("4:") for g in svar.grunner), moenster

    @pytest.mark.parametrize(
        "tekst",
        [
            "Kursen steg trolig på grunn av nyheter.",
            "Det skyldes en ny kontrakt.",
            "Det kan tyde på mer oppgang.",
            "Kursen vil fortsette opp.",
            "Kursen vil stige.",
            "Kursen ventes å stige.",
            "Det skyldtes en kontrakt.",
        ],
    )
    def test_4_gjetning_og_aarsaker(self, tekst):
        svar = kontroller(tekst, BLANDET)
        assert not svar.besto and any(g.startswith("4:") for g in svar.grunner)

    @pytest.mark.parametrize("ord_", ["børsdagen", "resultatet av sjekkene", "orientering", "rådata"])
    def test_4_ord_som_ikke_er_paa_lista(self, ord_):
        """«resultat» er ikke paa lista (FR-603), og «bør» stopper ikke «børs»."""
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _foer_formene(f"Det gjelder {ord_}.", BLANDET)

    @pytest.mark.parametrize("tekst", ["Snakk med en Rådgiver.", "Du bør kj­øpe."])
    def test_andre_tegn_slipper_ikke_gjennom(self, tekst):
        """Gjennomgangen (ECH): NFD og myk bindestrek."""
        assert not kontroller(tekst, BLANDET).besto

    def test_alle_grunnene_kommer_med(self):
        svar = kontroller("Retningen er positiv. Kjøp nå, kursen steg 3 %, trolig.", BLANDET)
        # Story 10.16: også punkt 5, fordi setningene ikke er former.
        assert {g[0] for g in svar.grunner} == {"1", "2", "3", "4", "5"}
        assert svar.grunn == "; ".join(svar.grunner)

    @pytest.mark.parametrize("styrke", ["2", 2.0, True, None])
    def test_styrken_i_grunnlaget_maa_vaere_et_heltall(self, styrke):
        with pytest.raises(TypeError):
            kontroller(GOD_TEKST, {**BLANDET, "styrke": styrke})


class TestRaden:
    def test_en_tekst_som_bestaar(self):
        modell = FalskModell()
        rad = lag_ki_rad(EMNE, BLANDET, REGELEN, modell)
        assert rad.besto and rad.tekst == GOD_TEKST and rad.grunn is None
        assert rad.promptversjon == PROMPTVERSJON
        assert (
            rad.tjeneste,
            rad.modell,
            rad.modell_id,
            rad.seed,
            rad.temperatur,
            rad.maskinvare,
            rad.ollama_versjon,
        ) == ("lokal", "gemma4:e4b", "dc35e8d9c606", 42, 0.0, "gpu", "0.35.1")
        assert rad.grunnlag == BLANDET and rad.regelen == REGELEN
        assert modell.prompter == [lag_prompt(BLANDET)]

    @pytest.mark.parametrize(
        "tekst, punkt",
        [
            ("Retningen er positiv.", "1"),
            ("Kursen steg 2,4 prosent.", "2"),
            ("Du bør kjøpe aksjen.", "3"),
            ("Det skyldes trolig nyheter.", "4"),
        ],
    )
    def test_hvert_punkt_stopper_en_tekst(self, tekst, punkt):
        """Story 10.2: en test med falsk modell viser at hvert av de fire
        punktene stopper en tekst. Teksten logges med grunnen og vises ikke."""
        rad = lag_ki_rad(EMNE, BLANDET, REGELEN, FalskModell(tekst))
        assert not rad.besto and rad.tekst == tekst
        assert rad.grunn.startswith(punkt + ":")
        assert not rad.modellen_feilet

    def test_merket_og_en_tekst_som_sier_det(self):
        grunnlag = {**BLANDET, "merke": "Utenfor målingen"}
        tekst = GOD_TEKST + " Grensene er ikke målt på denne aksjen."
        assert lag_ki_rad(EMNE, grunnlag, REGELEN, FalskModell(tekst)).besto

    @pytest.mark.parametrize(
        "feil, grunn",
        [
            (ModellFeilet("tidsavbrudd etter 60 s"), "modellen feilet: tidsavbrudd etter 60 s"),
            (ModellFeilet(), "modellen feilet"),
            (ModellFeilet("401 for key=abc123"), "modellen feilet: 401 for key=***"),
        ],
    )
    def test_modellen_feilet_gir_en_rad_uten_tekst(self, feil, grunn):
        """NFR-04, FR-604: ingenting reises videre, og raden sier hvorfor,
        uten noekler (gjennomgangen, BH14)."""
        rad = lag_ki_rad(EMNE, BLANDET, REGELEN, FalskModell(feil=feil))
        assert rad.modellen_feilet and not rad.besto
        assert rad.grunn == grunn
        assert (rad.tjeneste, rad.modell, rad.promptversjon) == ("lokal", "gemma4:e4b", PROMPTVERSJON)

    def test_en_lang_feilmelding_kortes_av(self):
        rad = lag_ki_rad(EMNE, BLANDET, REGELEN, FalskModell(feil=ModellFeilet("x" * 1000)))
        assert len(rad.grunn) <= len("modellen feilet: ") + 200

    @pytest.mark.parametrize("tekst", ["", "   ", None])
    def test_en_tom_tekst_er_at_modellen_feilet(self, tekst):
        rad = lag_ki_rad(EMNE, BLANDET, REGELEN, FalskModell(tekst))
        assert rad.modellen_feilet and rad.grunn == "modellen feilet: tom tekst"

    @pytest.mark.parametrize("svar", [None, "en tekst", {"tekst": "x"}])
    def test_et_svar_som_ikke_er_et_modellsvar(self, svar):
        """Gjennomgangen (BH15, ECH): en rad, ikke en feil som stopper hentingen."""
        rad = lag_ki_rad(EMNE, BLANDET, REGELEN, FalskModell(svar=svar or 0))
        assert rad.modellen_feilet and "ikke et Modellsvar" in rad.grunn

    @pytest.mark.parametrize(
        "kjoering",
        [
            dict(modell=""),
            dict(modell_id=""),
            dict(ollama_versjon=""),
            dict(seed=2**70),
            dict(temperatur="varm"),
            dict(maskinvare="GPU"),
        ],
    )
    def test_ugyldige_verdier_i_svaret(self, kjoering):
        """Gjennomgangen (VG5, ECH): en rad uten verdiene, ikke UgyldigKIRad."""
        rad = lag_ki_rad(EMNE, BLANDET, REGELEN, FalskModell(**kjoering))
        assert rad.modellen_feilet and rad.grunn == "modellen feilet: ugyldige verdier i svaret"
        assert rad.modell == "gemma4:e4b" and rad.seed is None

    def test_en_annen_feil_reises(self):
        """Bare feil hos modellen blir en rad. En feil i koden vaar skal synes."""
        with pytest.raises(ZeroDivisionError):
            lag_ki_rad(EMNE, BLANDET, REGELEN, FalskModell(feil=ZeroDivisionError()))

    @pytest.mark.parametrize(
        "emne, grunnlag",
        [
            (Emne.dagen(date(2026, 10, 15)), BLANDET),
            (EMNE, {"trend": 1}),
            (EMNE, {**BLANDET, "styrke": "2"}),
        ],
    )
    def test_feil_emne_eller_grunnlag_reises_foer_modellen_kalles(self, emne, grunnlag):
        """Gjennomgangen (ECH, BH11): ingen kall gaar tapt."""
        modell = FalskModell()
        with pytest.raises(ValueError):
            lag_ki_rad(emne, grunnlag, REGELEN, modell)
        assert modell.prompter == []


# Story 10.2d: de 13 tekstene Gemma skrev til demoen (3.4b), og en feil
# retning for hver retning. Story 10.2e: tekstene i demoen er laget paa nytt
# med versjon 3, og de 13 med versjon 2 ligger ved testene, uendret fra
# src/demo_ki_tekster.json paa 153aba8, saa testene fra 10.2d staar.
DEMOTEKSTENE = Path(__file__).resolve().parent / "demo_ki_tekster_versjon_2.json"
FEIL_RETNING = {"Positiv": "Negativ", "Negativ": "Positiv", "Blandet": "Positiv", "Ingen": "Positiv"}


def _demotekstene() -> list[tuple[str, str, dict]]:
    """(symbol, tekst, grunnlag) for hver rad i demo_ki_tekster.json."""
    radene = json.loads(DEMOTEKSTENE.read_text(encoding="utf-8"))["radene"]
    return [(r["symbol"], r["tekst"], r["grunnlag"]) for r in radene]


def _med_feil_retning(tekst: str, retning: str) -> str:
    """Bytter den foerste retningen teksten sier, med stor forbokstav som Gemma
    skriver den («Negativt», «Blandet», «av typen Ingen»), til en feil retning,
    og beholder boeyningen."""
    treff = re.search(rf"\b{retning}(t?)\b", tekst)
    if not treff:
        raise ValueError(f"teksten sier ikke retningen {retning}: {tekst[:80]}")
    return tekst[: treff.start()] + FEIL_RETNING[retning] + treff.group(1) + tekst[treff.end() :]


class TestFormeneGemmaSkriver:
    """Story 10.2d (gruppens svar 18.10 kl. 21:03): kontrollen leser retningen
    og styrken i formene Gemma skriver. Hullet ble funnet med mutant K2 i 3.4b."""

    def test_feil_retning_i_demotekstene_stoppes(self):
        """Ville feilet hvis en av de 13 tekstene i demoen, med retningen den
        foerst sier byttet til en feil, besto kontrollen."""
        tekstene = _demotekstene()
        assert len(tekstene) == 13
        # Gjennomgangen (BH10): stoppet av retningen, ikke av noe annet.
        slapp = [
            symbol
            for symbol, tekst, grunnlag in tekstene
            if not any(
                g.startswith("1: retningen")
                for g in kontroller(_med_feil_retning(tekst, grunnlag["retning"]), grunnlag).grunner
            )
        ]
        assert slapp == [], f"{len(slapp)} av 13 slapp gjennom: {slapp}"

    def test_demotekstene_bestaar_som_de_er(self):
        """Ville feilet hvis den nye kontrollen stoppet en av de 13 tekstene i
        demoen slik de staar, saa de maatte lages paa nytt."""
        for symbol, tekst, grunnlag in _demotekstene():
            svar = kontroller(tekst, grunnlag)
            # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
            assert not _eldre(svar), (symbol, svar.grunner)

    @pytest.mark.parametrize(
        "tekst",
        [
            "Dette signalet er Positivt, fordi to av de tre sjekkene ga utslag.",
            "Dette signalet er Negativt.",
            "Signalet er positiv.",
            "Signalet er altså positivt.",
            "Signalet er derfor negativt.",
            "Dette signalet er av typen Ingen.",
            "Dette signalet er av typen Positiv, fordi to av de tre sjekkene ga utslag.",
            "Signalet er ingen, fordi to av de tre sjekkene ga utslag.",
            "Signalet er ikke blandet.",
            "Retningen på signalet er positiv.",
            "Retningen til signalet er negativ.",
            "Dette er et positivt signal.",
            "Det er altså et negativt signal.",
            "Signalet er ikke et blandet signal.",
            # Gjennomgangen: omvendt ordstilling (BH2), ord mellom signalet og
            # verbet (BH3), fyll- og gradsord (BH4, ECH5), og anfoerselstegn og
            # fet skrift (BH5, ECH5).
            "Samlet er signalet positivt.",
            "Derfor er retningen positiv.",
            "Signalet for MOWI er Positivt.",
            "Signalet i dag er negativt.",
            "Dagens signal er Positivt.",
            "Signalet er samlet sett Negativt.",
            "Signalet er klart negativt.",
            "Dette er et sterkt positivt signal.",
            "Signalet er **Positivt**.",
            "Signalet er av typen «Ingen».",
            'Signalet er "Negativt".',
            "Signalet er: Negativt.",
        ],
    )
    def test_feil_retning_i_formene_stoppes(self, tekst):
        """Grunnlaget sier Blandet. Ville feilet hvis en av formene i punkt b
        slapp gjennom med feil retning."""
        svar = kontroller(tekst, BLANDET)
        assert not svar.besto and any(g.startswith("1: retningen") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "grunnlag, tekst",
        [
            (TRE_POSITIVE, "Dette signalet er Positivt, fordi alle tre sjekkene ga et positivt utslag."),
            (BLANDET, "Dette signalet er Blandet, fordi to av de tre sjekkene ga utslag."),
            (BLANDET, "Signalet er altså blandet."),
            (INGEN, "Dette signalet er av typen Ingen, fordi ingen av de tre sjekkene ga et utslag."),
            (INGEN, "Signalet er ingen, fordi ingen av de tre sjekkene ga utslag."),
            (BLANDET, "Signalet er ikke positivt."),
            (BLANDET, "Retningen på signalet er blandet."),
            (EN_POSITIV, "Dette er et positivt signal."),
            (BLANDET, "Dette signalet er av styrke to."),
            (TRE_POSITIVE, "Dette signalet er av styrke tre."),
            (INGEN, "Dette signalet er av styrke null."),
            (BLANDET, "Samlet er signalet blandet."),
            (
                {**BLANDET, "retning": "Negativ"},
                "Signalet for MOWI er **Negativt**, fordi to av de tre sjekkene ga utslag.",
            ),
        ],
    )
    def test_riktig_retning_og_styrke_i_formene_bestaar(self, grunnlag, tekst):
        """Ville feilet hvis en av formene i punkt b stoppet en tekst med
        riktig retning eller styrke."""
        svar = kontroller(tekst, grunnlag)
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _eldre(svar), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        ["Dette signalet er av styrke tre.", "Signalet er av styrke 1.", "Det er et signal av signalstyrke null."],
    )
    def test_feil_styrke_i_av_styrke_stoppes(self, tekst):
        """Grunnlaget sier styrke 2. Ville feilet hvis «av styrke N» med feil
        N slapp gjennom."""
        svar = kontroller(tekst, BLANDET)
        assert not svar.besto and any(g.startswith("1: styrken") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            "Trendens retning er positiv.",
            "Trenden ga et positivt utslag.",
            "Trenden ga et positivt signal.",
            # Gruppens svar 24.10 kl. 21:49: «bevegelsen ga et positivt utslag»
            # er et utsagn om én sjekk og stoppes naa, fordi bevegelsen er 0.
            # Formen staar med trenden, som er 1.
            "Interessen ga et negativt signal, og trenden ga et positivt utslag.",
            "Trendsignalet er positivt.",
            "Signalet er ingen garanti.",
            # Gjennomgangen: «det er et positivt signal» om en sjekk (BH1,
            # ECH1), en sjekk foran «signalet» (ECH2), bindestrek (BH7) og
            # retningen for hver sjekk etter «for» eller «på» (BH6, ECH3).
            "Kursen ligger over MA50, og det er et positivt signal.",
            "Dette signalet er Blandet. Trenden ga et positivt utslag, og det er et positivt signal.",
            "Volumet er høyt, og dette er et negativt signal for interessen.",
            "Trendens bidrag til signalet er positivt.",
            "Trendens retning på signalet er positiv.",
            "Trend-signalet er negativt.",
            "Signalet er positivt for trenden, men negativt for interessen.",
            # Gjennomgangen av rettingen (VG2): «negativt på bevegelse» er et
            # feil utsagn om én sjekk naar bevegelsen er 0, og stoppes i
            # TestEnSjekk. Formen staar med interessen, som er -1.
            "Signalet er positivt på trend, men negativt på interesse.",
        ],
    )
    def test_formene_om_en_sjekk_stoppes_ikke(self, tekst):
        """Grunnlaget sier Blandet. Ville feilet hvis kontrollen leste en form
        som gjelder én sjekk som retningen paa hele signalet, eller «Signalet
        er ingen garanti» som retningen Ingen."""
        svar = kontroller(tekst, BLANDET)
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _eldre(svar), svar.grunner

    @pytest.mark.parametrize(
        "tekst", ["Hver sjekk er av styrke én.", "Utslaget er av styrke tre.", "Trenden var av styrke én."]
    )
    def test_av_styrke_om_en_sjekk_stoppes_ikke(self, tekst):
        """Gjennomgangen (ECH8): grunnlaget sier styrke 2. Ville feilet hvis «av
        styrke N» om én sjekk eller et utslag ble lest som styrken paa hele
        signalet."""
        svar = kontroller(tekst, BLANDET)
        assert not any(g.startswith("1: styrken") for g in svar.grunner), svar.grunner

    def test_retningen_paa_signalet_gir_en_grunn(self):
        """Gjennomgangen (ECH4, VG6): ville feilet hvis «Retningen på signalet
        er positiv» ga samme grunn to ganger."""
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert len(_foer_formene("Retningen på signalet er positiv.", BLANDET)) == 1


# Story 10.2e: grunnlaget med dagen, som ki_grunnlag gir det for versjon 3.
DAGEN = {
    **BLANDET,
    "dager": 4,
    "dager_merke": "minst",
    "hovedindeksen": "falt",
    "aksjer_steg": 9,
    "aksjer_falt": 5,
    "bransjen": "steg",
}


class TestKontrollenVersjon3:
    """Story 10.2e, punkt c: tallene i grunnlaget, og retningen paa
    hovedindeksen og bransjen."""

    @pytest.mark.parametrize(
        "tekst",
        [
            # «i minst 4 børsdager» stoppes fra svaret 25.10 kl. 00:51
            # (TestDageneStoppes). Story 10.2i: antallene er tatt ut av
            # grunnlaget (test_tallene_fra_dagen_er_ikke_lov).
            "Hovedindeksen falt i dag, mens bransjen steg i snitt.",
            "I dag falt hovedindeksen.",
            "Hovedindeksen på Oslo Børs falt.",
            "Aksjene i samme bransje steg i snitt.",
            "Bransjen falt ikke.",
            "Aksjen på Oslo Børs steg.",
            "Hovedindeksen er ikke en del av regelen.",
        ],
    )
    def test_det_grunnlaget_sier_stoppes_fra_10_2i(self, tekst):
        """Besto fra 10.2e naar retningen stemte. Story 10.2i (svarene 5.11
        kl. 19:13 og 23:36): appen skriver hovedindeksen og bransjen, og alt om
        dem utenom ordlyden stoppes, ogsaa naar det stemmer med grunnlaget.
        Ville feilet hvis et riktig utsagn om hovedindeksen eller bransjen
        besto."""
        svar = kontroller(tekst, DAGEN)
        assert not svar.besto and any(g.startswith("1: om dagen") for g in svar.grunner), svar.grunner

    def test_en_henvisning_til_siden_bestaar(self):
        """Ville feilet hvis «Se endringen i tabellen» ble stoppet."""
        svar = kontroller("Se endringen i tabellen.", DAGEN)
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _eldre(svar), svar.grunner

    @pytest.mark.parametrize(
        "tekst", ["Signalet har vært slik i 7 børsdager.", "Elleve aksjer.", "Det gjelder 6 aksjer."]
    )
    def test_et_tall_som_ikke_staar_i_grunnlaget(self, tekst):
        """Ville feilet hvis kontrollen slapp et tall som ikke er et av
        antallene i grunnlaget eller regelens faste tall."""
        svar = kontroller(tekst, DAGEN)
        assert not svar.besto and any(g.startswith("2:") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize("tekst", ["Ni aksjer.", "Ni aksjer i lista steg, og fem falt.", "9 av aksjene steg."])
    def test_tallene_fra_dagen_er_ikke_lov(self, tekst):
        """Story 10.2i (svarene 5.11 kl. 19:13 og 23:36): antallene er ikke
        lenger i ANTALLENE, fordi appen skriver dem. Ville feilet hvis et
        antall aksjer var lov, ogsaa i et grunnlag fra foer 10.2i som har dem
        (var lov fra 10.2e)."""
        assert not kontroller(tekst, DAGEN).besto
        assert not kontroller(tekst, BLANDET).besto

    @pytest.mark.parametrize(
        "tekst",
        [
            "Hovedindeksen steg i dag.",
            "I dag steg hovedindeksen.",
            "Hovedindeksen på Oslo Børs gikk opp.",
            "Oslo Børs steg.",
            "Hovedindeksen var uendret.",
            "Hovedindeksen falt ikke.",
            "OSEBX steg.",
        ],
    )
    def test_feil_retning_paa_hovedindeksen(self, tekst):
        """Grunnlaget sier at hovedindeksen falt. Ville feilet hvis en tekst
        som sier noe annet, besto. Fra 10.2i stoppes alt om hovedindeksen
        utenom ordlyden, ogsaa det som stemmer (gjennomgangen, VG7)."""
        svar = kontroller(tekst, DAGEN)
        # Story 10.2i: stoppes som noe om dagen.
        assert not svar.besto and any(g.startswith("1: om dagen") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        ["Bransjen falt i snitt.", "Aksjene i samme bransje falt.", "Sektoren var uendret.", "Bransjen steg ikke."],
    )
    def test_feil_retning_paa_bransjen(self, tekst):
        svar = kontroller(tekst, DAGEN)
        assert not svar.besto and any(g.startswith("1: om dagen") for g in svar.grunner), svar.grunner

    def test_hovedindeksen_naar_feltet_mangler(self):
        """Ville feilet hvis teksten kunne si noe om hovedindeksen eller
        bransjen naar grunnlaget ikke har feltet."""
        uten = {k: v for k, v in DAGEN.items() if k not in ("hovedindeksen", "bransjen")}
        for tekst in ("Hovedindeksen falt.", "Bransjen steg."):
            assert not kontroller(tekst, uten).besto, tekst

    @pytest.mark.parametrize("tekst", ["Fem aksjer steg.", "9 aksjer falt.", "Ni av aksjene i lista falt."])
    def test_antallene_byttet(self, tekst):
        """Ville feilet hvis et antall aksjer besto. Fra 10.2i er antallene
        ikke i grunnlaget, og alt om antallet aksjer stoppes (VG7)."""
        svar = kontroller(tekst, DAGEN)
        # Story 10.2i: stoppes som noe om dagen.
        assert not svar.besto and any(g.startswith("1: om dagen") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst, grunn",
        [
            ("Hovedindeksen har steget.", "1: om dagen"),
            ("Børsen har gått opp i dag.", "1: om dagen"),
            ("Bransjen har sunket.", "1: om dagen"),
            ("Alle aksjene i lista steg.", "1: om dagen"),
            ("Begge aksjene falt.", "1: om dagen"),
        ],
    )
    def test_formene_fra_gjennomgangen_stoppes(self, tekst, grunn):
        """Gjennomgangen av 10.2e (BH3, BH4, ECH1, ECH3): ville feilet hvis
        perfektum slapp gjennom med feil retning, eller «alle» og «begge» ble
        lest som styrkens 3 og 2. Grunnlaget har ikke antallet i lista, saa
        «alle aksjene» kan ikke sjekkes og stoppes. Story 10.2i: alle stoppes
        som noe om dagen."""
        svar = kontroller(tekst, DAGEN)
        assert not svar.besto and any(g.startswith(grunn) for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize("tekst", ["Aksjen på børsen steg.", "Hovedindeksen har sunket.", "Bransjen har økt."])
    def test_formene_fra_gjennomgangen_stoppes_fra_10_2i(self, tekst):
        """Gjennomgangen av 10.2e (BH5, VG3): besto, fordi «Aksjen på børsen
        steg» gjelder aksjen. Story 10.2i: boersen, hovedindeksen og bransjen
        nevnes bare med ordlyden, saa alle tre stoppes. Ville feilet hvis en
        av dem besto."""
        svar = kontroller(tekst, DAGEN)
        assert not svar.besto and any(g.startswith("1: om dagen") for g in svar.grunner), svar.grunner

    def test_dagene_byttet_med_styrken(self):
        """Grunnlaget sier styrke 2 og 4 dager. Ville feilet hvis «to børsdager
        på rad» besto."""
        svar = kontroller("Signalet har vært slik i to børsdager på rad.", DAGEN)
        assert not svar.besto and any(g.startswith("1: dagene") for g in svar.grunner), svar.grunner


# Gruppens svar 24.10 kl. 21:49 (malinger.md §43): grunnlaget for MOWI, ORK og
# SALM 23.10, der bare trenden ga utslag, og for EQNR og AKRBP, der trenden og
# bevegelsen ga det. Antallene er vaare egne (regel 16).
BARE_TRENDEN = {
    **EN_POSITIV,
    "dager": 2,
    "hovedindeksen": "steg",
    "aksjer_steg": 8,
    "aksjer_falt": 7,
    "bransjen": "steg",
}
TREND_OG_BEVEGELSE = {**BARE_TRENDEN, "bevegelse": 1, "styrke": 2, "dager": 1}


class TestEnSjekk:
    """Gruppens svar 24.10 kl. 21:49, punkt b: et utsagn om én sjekk, med
    navnet og utslaget, skal stemme med fortegnet i grunnlaget."""

    @pytest.mark.parametrize(
        "tekst, dager",
        [
            # De tre tekstene i §43 som sa feil om interessen (MOWI, ORK, SALM).
            (
                "Dette signalet er Positivt med styrke én, fordi trenden ga et positivt utslag og interessen ga et "
                "positivt utslag. Signalet har hatt samme retning og styrke i to børsdager.",
                2,
            ),
            (
                "Dette signalet er Positivt med styrke én, fordi trenden ga et positivt utslag og interessen ga et "
                "positivt utslag. Signalet har hatt samme retning og styrke i to børsdager på rad.",
                2,
            ),
            (
                "Dette signalet er Positivt med styrke én, fordi trenden ga et positivt utslag og interessen ga et "
                "positivt utslag. Signalet har hatt samme retning og styrke i tre børsdager.",
                3,
            ),
        ],
    )
    def test_de_tre_tekstene_i_43_som_sa_feil_om_interessen(self, tekst, dager):
        """Ville feilet hvis kontrollen slapp en tekst som sier at interessen
        ga utslag der grunnlaget sier 0, slik de tre gjorde i §43. Stoppet av
        sjekken av interessen, og etter svaret 24.10 kl. 23:23 ogsaa av dagene
        med egne ord, og ingenting annet."""
        svar = kontroller(tekst, {**BARE_TRENDEN, "dager": dager})
        assert not svar.besto and any(g.startswith("1: sjekken interesse") for g in svar.grunner), svar.grunner
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert all(g.startswith(("1: sjekken interesse", "1: dagene")) for g in _eldre(svar)), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            "Interessen ga et utslag.",
            "Bevegelsen ga et negativt utslag.",
            "Trenden ga et negativt utslag.",
            "Trenden ga ikke noe utslag.",
            "Trenden og interessen ga positive utslag.",
            "Trend, bevegelse og interesse ga et positivt utslag.",
            "Interessen slo ut.",
            "Trenden slo ikke ut.",
            "Interessen er positiv.",
            "Trenden ga ikke et positivt utslag.",
            "Ingen sjekk ga utslag på trenden.",
            "Det var et positivt utslag på interessen.",
            "Trendsjekken ga et negativt utslag.",
        ],
    )
    def test_feil_om_en_sjekk_stoppes(self, tekst):
        """Grunnlaget sier at bare trenden ga et positivt utslag. Ville feilet
        hvis en av formene sa noe annet om én sjekk og slapp gjennom."""
        svar = kontroller(tekst, EN_POSITIV)
        assert not svar.besto and any(g.startswith("1: sjekken") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            "Trenden ga et positivt utslag.",
            "Trenden ga utslag, mens bevegelse og interesse ikke ga noe utslag.",
            "Interessen ga ikke utslag.",
            "Interessen ga ikke et positivt utslag.",
            "Bevegelsen og interessen slo ikke ut.",
            "Trenden er positiv.",
            "Det var ikke noe utslag på interessen.",
            "Ingen sjekk ga utslag på interesse.",
        ],
    )
    def test_riktig_om_en_sjekk_bestaar(self, tekst):
        """Ville feilet hvis kontrollen stoppet et riktig utsagn om én sjekk."""
        svar = kontroller(tekst, EN_POSITIV)
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _eldre(svar), svar.grunner

    def test_ingen_sjekk_ga_utslag_paa_en_sjekk_er_ikke_styrken(self):
        """Teksten for EQNR og AKRBP i §43 ble stoppet fordi «Ingen sjekk ga»
        ble lest som styrke 0. Ville feilet hvis «ingen sjekk ga utslag på»
        en sjekk fortsatt ble lest som styrken, eller ikke ble sjekket mot
        den sjekken."""
        tekst = (
            "Dette signalet er Positivt med styrke to, fordi trenden ga et positivt utslag og bevegelsen ga et "
            "positivt utslag. Ingen sjekk ga utslag på interesse."
        )
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _foer_formene(tekst, TREND_OG_BEVEGELSE), kontroller(tekst, TREND_OG_BEVEGELSE).grunner
        svar = kontroller(tekst, {**TREND_OG_BEVEGELSE, "interesse": 1, "styrke": 3})
        assert not svar.besto and any(g.startswith("1: sjekken interesse") for g in svar.grunner), svar.grunner
        assert not any(g.startswith("1: styrken «Ingen") for g in svar.grunner), svar.grunner

    def test_ingen_sjekk_uten_en_sjekk_er_fortsatt_styrken(self):
        """MPCC i §43: «Ingen sjekk ga et positivt utslag» med styrke 2. Ville
        feilet hvis det ikke lenger ble lest som styrken."""
        svar = kontroller("Ingen sjekk ga et positivt utslag.", {**BLANDET, "retning": "Negativ"})
        assert not svar.besto and any(g.startswith("1: styrken") for g in svar.grunner), svar.grunner

    def test_listen_over_tankestrek_er_styrken(self):
        """DNB i §43: ville feilet hvis «ingen av de tre sjekkene – trend,
        bevegelse og interesse – ga et utslag» ble lest som at hver sjekk ga
        utslag."""
        tekst = (
            "Dette signalet er av typen Ingen, fordi ingen av de tre sjekkene – trend, bevegelse og interesse – "
            "ga et utslag."
        )
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _foer_formene(tekst, INGEN), kontroller(tekst, INGEN).grunner


class TestMinst:
    """Gruppens svar 24.10 kl. 21:49, punkt b, og 25.10 kl. 00:51: modellen
    nevner ikke dagene, saa «minst» om dagene og ethvert antall dager stoppes,
    med og uten merket. Testene fra 21:49 og 23:23 som godtok dagene, er snudd."""

    @pytest.mark.parametrize(
        "tekst",
        [
            # Formene fra §43, der grunnlaget ikke hadde merket.
            "Signalet har hatt samme retning og styrke i minst to børsdager.",
            "Det har vært minst to børsdager med samme retning og styrke.",
            "Signalet har hatt samme retning og styrke i minst to børsdager på rad.",
            "Det har vært to bølger av samme retning og styrke, fordi feltet dager er minst.",
            # Ordlyden fra 23:23 med merket, som bestod da.
            "Signalet har hatt samme retning og styrke i minst 4 børsdager.",
        ],
    )
    def test_minst_om_dagene_stoppes(self, tekst):
        """Ville feilet hvis «minst» om dagene slapp gjennom, slik seks
        tekster i §43 gjorde."""
        svar = kontroller(tekst, BARE_TRENDEN)
        assert not svar.besto and any(g.startswith("1: «minst»") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            "Minst én sjekk ga utslag.",
            "Det ble handlet mye på en dag kursen steg, og i dag er signalet det samme.",
        ],
    )
    def test_minst_om_sjekkene_og_en_dag_som_vanlig_ord_bestaar(self, tekst):
        """Ville feilet hvis «minst» om sjekkene eller «en dag» som vanlig ord
        ble stoppet."""
        svar = kontroller(tekst, BARE_TRENDEN)
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _eldre(svar), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            # Ordlyden fra 23:23, som bestod da.
            "Signalet har hatt samme retning og styrke i 2 børsdager på rad.",
            "Minst én sjekk ga utslag. Signalet har vært slik i 2 børsdager på rad.",
            # Riktig antall med egne ord, som bestod foer 23:23.
            "Signalet har hatt samme retning og styrke i to børsdager.",
            "Signalet har hatt samme retning og styrke i to børsdager på rad.",
            "Signalet har hatt samme retning og styrke i fire børsdager.",
            "Signalet har vært slik i 4 børsdager på rad.",
            "Det har vært fire børsdager med samme retning og styrke.",
        ],
    )
    def test_ethvert_antall_dager_stoppes(self, tekst):
        """Gruppens svar 25.10 kl. 00:51. Ville feilet hvis et antall dager,
        ogsaa det riktige eller ordlyden fra 23:23, slapp gjennom."""
        for grunnlag in (BARE_TRENDEN, DAGEN, EN_POSITIV):
            svar = kontroller(tekst, grunnlag)
            assert not svar.besto and any(g.startswith("1: dagene") for g in svar.grunner), svar.grunner


class TestGjennomgangenAvRettingen:
    """Gjennomgangen 24.10 av rettingen etter svaret kl. 21:49 (BH, ECH, VG)."""

    @pytest.mark.parametrize(
        "tekst",
        [
            # BH1: ord mellom «ga» og «utslag» etter «ingen sjekk».
            "Ingen sjekk ga dessverre noe utslag på interessen.",
            # BH2: «ikke» inne i perfektum.
            "Trenden har ikke gitt utslag.",
            # BH3, ECH6: genitiv og fortegnet etter «ut».
            "Trendens utslag var negativt.",
            "Trenden slo ut negativt.",
            # BH5, ECH7: verbet underforstaatt etter «og».
            "Trenden ga et positivt utslag, og interessen et negativt.",
            # ECH5: et gradsord foran fortegnet.
            "Interessen ga et sterkt positivt utslag.",
            # BH10, ECH4: «eller» i lista etter «ingen sjekk ga utslag på».
            "Ingen sjekk ga utslag på bevegelsen eller trenden.",
            # VG2: «signal» og «negativt på» om én sjekk.
            "Interessen ga et positivt signal.",
            "Signalet er positivt på trend, men negativt på bevegelse.",
            # «eller» uten «verken» sier ikke hvilken sjekk.
            "Trenden eller interessen ga utslag.",
        ],
    )
    def test_feil_om_en_sjekk_i_formene_fra_gjennomgangen_stoppes(self, tekst):
        """Grunnlaget sier at bare trenden ga et positivt utslag. Ville feilet
        hvis en av formene slapp gjennom."""
        svar = kontroller(tekst, EN_POSITIV)
        assert not svar.besto and any(g.startswith(("1: sjekk", "1: styrken")) for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            "Verken bevegelsen eller interessen ga utslag.",
            "Hverken bevegelsen eller interessen slo ut.",
            "Interessen har ikke gitt utslag.",
            "Trendens utslag var positivt.",
            "Trenden slo ut positivt.",
            "Trenden ga et klart positivt utslag, og interessen ikke noe utslag.",
            "Ingen sjekk ga utslag på bevegelse eller interesse.",
            "Signalet er positivt for trenden.",
        ],
    )
    def test_riktig_om_en_sjekk_i_formene_fra_gjennomgangen_bestaar(self, tekst):
        """Ville feilet hvis en riktig form fra gjennomgangen ble stoppet."""
        svar = kontroller(tekst, EN_POSITIV)
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _eldre(svar), svar.grunner

    def test_en_sjekk_som_mangler_i_grunnlaget_stoppes(self):
        """ECH: ville feilet hvis et utsagn om en sjekk som mangler i
        grunnlaget, slapp gjennom uten aa bli sjekket."""
        grunnlag = {k: v for k, v in EN_POSITIV.items() if k != "interesse"}
        svar = kontroller("Interessen ga ikke utslag.", grunnlag)
        assert not svar.besto and any("grunnlaget sier ingenting" in g for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            # Gruppens svar 25.10 kl. 00:51: uten dagene.
            "Minst én sjekk ga utslag, og signalet er positivt.",
            "Minst én sjekk ga utslag sammenlignet med de siste 20 dagene.",
            "Minst én sjekk ga utslag i  dag.",
            "Snittet for de siste 50 børsdager.",
            "Vinduet er 20 dager.",
        ],
    )
    def test_minst_om_sjekkene_og_regelens_vinduer_bestaar(self, tekst):
        """BH6, ECH8, ECH9: ville feilet hvis «minst» om sjekkene i en setning
        om dagene, eller regelens vinduer, ble lest som dagene."""
        svar = kontroller(tekst, BARE_TRENDEN)
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _eldre(svar), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            "Signalet har holdt seg åtte børsdager.",
            "Signalet har vært slik i hele tre børsdager.",
            "Signalet har hatt samme retning og styrke i tre børsdager.",
            "Det har vært tre børsdager.",
            "Signalet har vært slik tre børsdager etter hverandre.",
        ],
    )
    def test_feil_antall_dager_uten_paa_rad_stoppes(self, tekst):
        """BH7, ECH1, ECH2, VG1: grunnlaget sier 2 dager. Ville feilet hvis et
        feil antall dager slapp gjennom fordi teksten ikke har «i» eller «på
        rad» (8 er ogsaa aksjer_steg, saa punkt 2 fanger det ikke)."""
        svar = kontroller(tekst, BARE_TRENDEN)
        assert not svar.besto and any(g.startswith("1: dagene") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            "Signalet har holdt seg fire børsdager.",
            "Det har vært fire børsdager.",
            "Signalet har vært slik fire børsdager etter hverandre.",
        ],
    )
    def test_eksakt_med_merket_uten_i_stoppes(self, tekst):
        """BH7, VG1: grunnlaget sier minst 4. Ville feilet hvis et eksakt
        antall dager uten «i» slapp gjennom med merket."""
        svar = kontroller(tekst, DAGEN)
        assert not svar.besto and any(g.startswith("1: dagene") for g in svar.grunner), svar.grunner

    def test_minst_foer_i_med_merket_stoppes(self):
        """BH8: bestod etter rettingen kl. 21:49. Gruppens svar 25.10 kl.
        00:51: dagene stoppes i enhver form. Ville feilet hvis den besto."""
        svar = kontroller("Signalet har vært slik minst i fire børsdager.", DAGEN)
        assert not svar.besto and any(g.startswith("1: dagene") for g in svar.grunner), svar.grunner


# Grunnlaget for EQNR, AKRBP og FRO 23.10 i §44 og §45, der trenden og
# bevegelsen ga utslag, og for VAR og TEL. Svaret 25.10 kl. 00:51: grunnlaget
# har ikke dagene. Antallene er vaare egne (regel 16).
TO_POSITIVE = {k: v for k, v in TREND_OG_BEVEGELSE.items() if k != "dager"} | {"retning": "Positiv"}
TRE_POSITIVE_DAGEN = {**TRE_POSITIVE, "hovedindeksen": "steg", "aksjer_steg": 8, "aksjer_falt": 7}
INGEN_DAGEN = {**INGEN, "hovedindeksen": "steg", "aksjer_steg": 8, "aksjer_falt": 7}
DAGEN_UTEN_DAGENE = {k: v for k, v in DAGEN.items() if k not in ("dager", "dager_merke")}
# Aksjen paa bildet av aksjesiden i README-en (tests/test_docker.py).
BILDEAKSJEN = "BRFE"


class TestDageneStoppes:
    """Gruppens svar 25.10 kl. 00:51: modellen faar ikke dagene og nevner dem
    ikke. Kontrollen stopper dagene i enhver form."""

    def test_tekstene_fra_45_stoppes(self):
        """VAR og TEL i §45, med «det første signalet» og ordlyden fra 23:23.
        Ville feilet hvis en av dem slapp gjennom."""
        var = (
            "Signalet er Positivt fordi trenden ga et positivt utslag, bevegelsen ga et positivt utslag, og "
            "interessen ga et positivt utslag. Dette er det første signalet med denne retningen og styrken, "
            'som er "i dag for første gang".'
        )
        tel = (
            "Signalet er Ingen fordi trenden ga ikke utslag, bevegelsen ga ikke utslag, og interessen ga ikke "
            "utslag. Dette er det første signalet i dag for første gang."
        )
        for tekst, grunnlag in ((var, TRE_POSITIVE_DAGEN), (tel, INGEN_DAGEN)):
            svar = kontroller(tekst, grunnlag)
            # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
            # Gjennomgangen av 10.16 (TH1): _eldre(svar) maa ha en grunn, ellers er all() sann
            # for en tom liste, og testen besto om _dagene ble tatt ut av punkt 1.
            assert not svar.besto and _eldre(svar), svar.grunner
            assert all(g.startswith("1: dagene") for g in _eldre(svar)), svar.grunner

    def test_formene_fra_44_stoppes(self):
        """EQNR, AKRBP og FRO («i minst én børsdag») og VAR («det tredje på
        rad») i §44. Ville feilet hvis en av formene slapp gjennom som dagene."""
        svar = kontroller("Dette signalet har hatt samme retning og styrke i minst én børsdag.", TO_POSITIVE)
        assert not svar.besto and any(g.startswith("1: «minst» om dagene") for g in svar.grunner), svar.grunner
        svar = kontroller("Dette er det tredje på rad at signalet har hatt samme retning og styrke.", TRE_POSITIVE)
        assert not svar.besto and any(g.startswith("1: dagene «tredje på rad»") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            # Ordlyden fra 23:23, i alle fire former, og i anfoerselstegn.
            "Signalet har i dag for første gang denne retningen og styrken.",
            "I dag for første gang har signalet denne retningen og styrken.",
            "Signalet har hatt samme retning og styrke i 2 børsdager på rad.",
            "Signalet har hatt samme retning og styrke i minst 4 børsdager.",
            "Signalet har hatt samme retning og styrke i minst 1 børsdag.",
            'Signalet har hatt samme retning og styrke i "i dag for første gang".',
            # Ordenstall og «for første gang».
            "Signalet har denne retningen for første gang.",
            "Signalet har denne retningen for andre gang.",
            "Dette er det andre på rad.",
            "Det er den femte børsdagen.",
            "Det er den 4. dagen.",
            "Dette er det første signalet med denne retningen.",
            "Signalet er det første med denne retningen.",
            "Det er det tredje positive signalet.",
            # Antall, med og uten «i» eller «på rad».
            "Signalet har vært slik i 1 børsdag.",
            "Signalet har vært slik i fire børsdager på rad.",
            "Signalet har vært slik 4 børsdager på rad.",
            "Signalet har vært slik i 4 dager på rad.",
            "Signalet har holdt seg 20 børsdager.",
            "Signalet har vart 50 dager.",
            "Signalet har vært slik i 4 handelsdager.",
            # Uten tall.
            "Signalet har vært det samme flere dager på rad.",
            "Signalet har vært det samme dager i trekk.",
            "Signalet har vært slik dager etter hverandre.",
            "Signalet har vært slik flere ganger.",
            "Nok en gang er signalet slik.",
            "Signalet er det samme som i går.",
            "Signalet har vært slik siden mandag.",
            "Signalet har vært slik i flere dager.",
            "Signalet er fortsatt positivt.",
            "Signalet har vært slik lenge.",
            "Signalet har vært slik i to uker.",
            "Dette er et nytt signal.",
            "Signalet er nytt.",
            # Gjennomgangen 25.10 kl. 11 (ECH1): «de siste» med et annet tall
            # enn vinduene, i bestemt form, eller uten tall.
            "Signalet har vært negativt de siste 3 børsdager.",
            "Signalet har vært negativt de siste tre børsdager.",
            "Signalet har vært negativt de siste 4 børsdagene.",
            "Signalet har vært negativt de tre siste børsdagene.",
            "Signalet har vært negativt de siste dagene.",
            "Signalet har vært negativt de siste ukene.",
            # ECH2: et vindu etter et verb om varighet.
            "Kursen har ligget over snittet 50 dager.",
            "Trenden har vært positiv 50 dager.",
            "Signalet har vært positivt 20 dager, og interessen måles mot snittet.",
            "Signalet har vært positivt femti dager med trenden over snittet.",
            # ECH3, BH4, VG7: flere former uten tall.
            "Signalet er negativt igjen.",
            "Signalet fortsetter å være positivt.",
            "Signalet var også negativt forrige børsdag.",
            "Signalet er det samme som dagen før.",
            "Det nye signalet er positivt.",
            "Et nytt positivt signal.",
            "Signalet ble helt nytt.",
            "Signalet har vært slik en stund.",
            "Signalet har vært slik i flere måneder.",
            "Signalet er det samme som sist.",
            "Signalet har holdt seg i ukene som har gått.",
            "Signalet har fremdeles denne retningen.",
            "Signalet har vært slik hele uken.",
            "Signalet har vært slik i en uke.",
            # Gjennomgangen 25.10 kl. 13 (ECH1): appens setning for 1 dag.
            "Signalet ble slik i dag.",
            "Signalet ble slik denne dagen.",
        ],
    )
    def test_dagene_i_enhver_form_stoppes(self, tekst):
        """Ville feilet hvis dagene slapp gjennom i en av formene, med eller
        uten tall, ogsaa ordlyden fra 23:23."""
        for grunnlag in (TO_POSITIVE, DAGEN, BLANDET):
            svar = kontroller(tekst, grunnlag)
            assert not svar.besto and any(g.startswith(("1: dagene", "1: «minst»")) for g in svar.grunner), (
                grunnlag,
                svar.grunner,
            )

    @pytest.mark.parametrize(
        "tekst, grunnlag",
        [
            # Gjennomgangen 25.10 (ECH1, BH3): «andre … i dag» er ikke dagene.
            ("Trenden og de andre sjekkene i dag ga dette.", DAGEN_UTEN_DAGENE),
            ("De andre aksjene i dag steg.", DAGEN_UTEN_DAGENE),
            ("Snittet for de andre dagene.", DAGEN_UTEN_DAGENE),
            # ECH2, VG4: «andre» og «annen» som «other».
            ("Andre dager kan bli annerledes.", DAGEN_UTEN_DAGENE),
            ("Det ble handlet mye på en annen dag enn i dag.", DAGEN_UTEN_DAGENE),
            ("Ingen andre signaler er med.", DAGEN_UTEN_DAGENE),
            ("Den andre sjekken ga ikke utslag.", TRE_POSITIVE),
            ("Bevegelsen og de andre sjekkene ga et positivt utslag.", TRE_POSITIVE),
            # ECH3: et tall som slutter en setning, foran «Dagen».
            ("Signalet har styrke 2. Dagen var rolig for hovedindeksen, som falt.", DAGEN_UTEN_DAGENE),
            # ECH5: regelens vinduer med ordet i setningen.
            ("Vinduet er 20 dager.", DAGEN_UTEN_DAGENE),
            ("Snittet for 50 dager.", DAGEN_UTEN_DAGENE),
            ("Hovedindeksen falt i dag.", DAGEN_UTEN_DAGENE),
            ("Trenden og de andre sjekkene i dag ga dette.", BLANDET),
            # Gjennomgangen 25.10 kl. 11 (ECH1, ECH5): regelens vinduer etter
            # «siste», og vinduene for bevegelsen og interessen.
            (
                "Kursen ligger over snittet for de siste 50 børsdagene, og endringen var stor "
                "sammenlignet med de siste 20 dagene.",
                DAGEN_UTEN_DAGENE,
            ),
            ("Bevegelsen måles over 20 dager.", DAGEN_UTEN_DAGENE),
            ("Interessen måler volumet mot 20 dager.", DAGEN_UTEN_DAGENE),
            ("Volumet sammenlignes med 20 handelsdager.", DAGEN_UTEN_DAGENE),
            ("Volumet er høyere enn snittet over de siste 20 handelsdagene.", DAGEN_UTEN_DAGENE),
            ("Hovedindeksen var uendret.", {**DAGEN_UTEN_DAGENE, "hovedindeksen": "uendret"}),
        ],
    )
    def test_riktige_tekster_bestaar(self, tekst, grunnlag):
        """Ville feilet hvis en riktig tekst ble stoppet som dagene. Story
        10.2i: tekstene om hovedindeksen og aksjene stoppes naa som noe om
        dagen (TestOmDagen), saa for dem sjekkes bare at de ikke stoppes som
        dagene."""
        svar = kontroller(tekst, grunnlag)
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        om_dagene = [g for g in _eldre(svar) if not g.startswith("1: om dagen")]
        assert not om_dagene, svar.grunner
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _eldre(svar) or any(g.startswith("1: om dagen") for g in _eldre(svar))

    def test_prompten_har_ikke_dagene(self):
        """Ville feilet hvis prompten forklarte dagene, hadde ordlyden fra
        23:23 eller «minst», eller ikke sa at teksten ikke nevner dagene."""
        for grunnlag in (BLANDET, DAGEN_UTEN_DAGENE):
            prompt = lag_prompt(grunnlag)
            assert "Ordlyden for dagene" not in prompt
            # Story 10.9: «minst» bare ved moenster 3.
            assert all("minst" not in linje.lower() or "siste_måned" in linje for linje in prompt.splitlines())
            assert "- dager" not in prompt and '"dager' not in prompt
        blokk = REGLER.split("Regler for teksten:", 1)[1].split("\n\n", 1)[0].splitlines()
        assert any(linje.startswith("- Ikke si hvor lenge signalet har vart") for linje in blokk)

    def test_avtrykket_dekker_lag_prompt(self):
        """VG2, BH7 i gjennomgangen 25.10: ville feilet hvis avtrykket bare
        dekket reglene, slik at en endret lag_prompt ga samme versjon."""
        assert inspect.getsource(lag_prompt) in _promptteksten()

    def test_bildet_viser_en_aksje_der_teksten_besto(self):
        """VG7, gruppens svar 24.10 kl. 23:23 (b): ville feilet hvis bildet av
        aksjesiden viste en demoaksje der KI-teksten ble stoppet."""
        radene = json.loads((Path(__file__).parents[1] / "src" / "demo_ki_tekster.json").read_text("utf-8"))["radene"]
        assert next(r for r in radene if r["symbol"] == BILDEAKSJEN)["besto"] is True


class TestOmDagen:
    """Story 10.2i, gruppens svar 5.11 kl. 19:13 og 23:36: appen skriver
    hovedindeksen, bransjen og antallene, og kontrollen (FR-603) stopper alt
    annet om hovedindeksen, bransjen, boersen og antallet aksjer enn
    ordlyden fra prompten, ordrett og som en hel setning."""

    SAMME = {**BLANDET, "hovedindeksen": "falt", "aksjen": "falt"}
    MOTSATT = {**BLANDET, "hovedindeksen": "falt", "aksjen": "steg"}
    UENDRET = {**BLANDET, "hovedindeksen": "falt", "aksjen": "uendret"}
    FORKLARING = "Trenden ga et positivt utslag, og interessen ga et negativt utslag."

    @pytest.mark.parametrize("grunnlag, ordlyd", [(SAMME, SAMME_VEI), (MOTSATT, MOTSATT_VEI)])
    def test_ordlyden_ordrett_bestaar(self, grunnlag, ordlyd):
        """Ville feilet hvis kontrollen stoppet ordlyden grunnlaget gir, som
        egen setning foerst, sist eller alene."""
        for tekst in (f"{self.FORKLARING} {ordlyd}", f"{ordlyd} {self.FORKLARING}", ordlyd):
            svar = kontroller(tekst, grunnlag)
            # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
            assert not _eldre(svar), (tekst, svar.grunner)

    @pytest.mark.parametrize("grunnlag, feil", [(SAMME, MOTSATT_VEI), (MOTSATT, SAMME_VEI)])
    def test_byttede_retninger_stoppes(self, grunnlag, feil):
        """Ville feilet hvis den andre ordlyden enn den grunnlaget gir,
        besto: aksjen og hovedindeksen byttet om."""
        svar = kontroller(f"{self.FORKLARING} {feil}", grunnlag)
        assert not svar.besto and any("om dagen" in g for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize("grunnlag", [BLANDET, UENDRET, {**BLANDET, "aksjen": "steg"}])
    def test_ordlyden_uten_ordlyd_i_grunnlaget_stoppes(self, grunnlag):
        """Ville feilet hvis ordlyden besto naar grunnlaget ikke gir den:
        uten hovedindeksen, med aksjen uendret, eller uten dagen."""
        for ordlyd in (SAMME_VEI, MOTSATT_VEI):
            assert not kontroller(f"{self.FORKLARING} {ordlyd}", grunnlag).besto

    @pytest.mark.parametrize(
        "tekst",
        [
            # Ordlyden inne i en annen setning eller endret (HVDO i demoen 6.11).
            "Interessen ga et negativt utslag, og aksjen gikk samme vei som hovedindeksen.",
            "Aksjen gikk ikke samme vei som hovedindeksen.",
            "Aksjen gikk samme vei som hovedindeksen i dag.",
            "«Aksjen gikk samme vei som hovedindeksen.»",
            "aksjen gikk samme vei som hovedindeksen.",
        ],
    )
    def test_ordlyden_bare_ordrett_som_egen_setning(self, tekst):
        """Laerdommen fra §44: ordlyden ble satt inn i en annen setning. Ville
        feilet hvis ordlyden besto inne i en setning, nektet, med noe lagt
        til, i anfoerselstegn eller med liten forbokstav."""
        assert not kontroller(tekst, self.SAMME).besto

    @pytest.mark.parametrize(
        "tekst",
        [
            "Hovedindeksen falt.",
            "I dag falt hovedindeksen.",
            "Hovedindeksen er ikke en del av regelen.",
            "OSEBX falt.",
            "Indeksen falt.",
            "Bransjen steg i snitt.",
            "Aksjene i samme bransje steg i snitt.",
            "Sektoren falt.",
            "Børsen falt.",
            "Oslo Børs falt.",
            "Aksjen på Oslo Børs steg.",
            "Markedet falt.",
            "Ni aksjer i lista steg.",
            "Sju aksjer steg og sju falt.",
            "Flere aksjer falt enn steg.",
            "De fleste aksjene falt.",
            "Aksjen fulgte ikke lista.",
            "Aksjen gikk i takt med resten.",
            "Aksjen gikk motsatt vei.",
            "Aksjen gikk samme vei som de andre.",
        ],
    )
    def test_alt_annet_om_dagen_stoppes(self, tekst):
        """Ville feilet hvis kontrollen slapp noe om hovedindeksen, indeksen,
        bransjen, sektoren, boersen, markedet eller antallet aksjer som ikke
        er ordlyden, ogsaa naar det stemmer med dagen, som «Hovedindeksen
        falt» med hovedindeksen falt i grunnlaget."""
        svar = kontroller(tekst, self.SAMME)
        assert not svar.besto and any("om dagen" in g for g in svar.grunner), (tekst, svar.grunner)

    @pytest.mark.parametrize(
        "tekst",
        [
            # Story 10.9, del F: «over», fordi trend er 1 i grunnlaget og
            # kontrollen naa leser maalingen.
            "Kursen ligger over snittet for de siste 50 børsdagene.",
            "Bevegelsen måles mot de siste 20 børsdagene.",
            "Se endringen i tabellen.",
            UTENFOR.strip(),
        ],
    )
    def test_regelens_vinduer_og_merket_bestaar(self, tekst):
        """Ville feilet hvis «børsdagene» i regelens vinduer eller «aksjene
        grensene er målt på» i merket ble stoppet som noe om dagen."""
        svar = kontroller(tekst, {**self.SAMME, "merke": "Utenfor målingen"})
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _eldre(svar), svar.grunner

    def test_kontrollen_og_prompten_bruker_samme_ordlyd(self):
        """VG1 i 10.2e: ville feilet hvis kontrollen godtok en annen ordlyd
        enn prompten gir for det samme grunnlaget."""
        for grunnlag in (self.SAMME, self.MOTSATT):
            ordlyd = ordlyd_om_hovedindeksen(grunnlag)
            assert ORDLYDEN.format(ordlyd=ordlyd) in lag_prompt(grunnlag)
            assert kontroller(ordlyd, grunnlag).besto


class TestOmDagenEtterGjennomgangen:
    """Gjennomgangen av svarene 5.11 kl. 19:13 og 23:36 (BH1-BH3, BH7, VG1,
    VG4, VG5, ECH1-ECH4, ECH7)."""

    GRUNNLAG = {**BLANDET, "hovedindeksen": "steg", "aksjen": "steg"}
    FORKLARING = "Trenden ga et positivt utslag, og interessen ga et negativt utslag."

    @pytest.mark.parametrize(
        "tekst, aksjen, besto",
        [
            ("Aksjen steg i dag.", "steg", True),
            ("Aksjen falt i dag.", "steg", False),
            ("Aksjen steg i dag.", "falt", False),
            ("Aksjen var uendret.", "falt", False),
            ("Aksjen gikk ned.", "falt", True),
            ("Aksjen steg i dag.", None, False),
        ],
    )
    def test_aksjen_stemmer_med_feltet(self, tekst, aksjen, besto):
        """BH1, VG1, ECH1: ville feilet hvis teksten kunne si en annen
        retning paa aksjen enn feltet aksjen, blant dem byttede retninger,
        eller en retning naar feltet mangler."""
        grunnlag = {k: v for k, v in self.GRUNNLAG.items() if k != "aksjen"}
        if aksjen is not None:
            grunnlag["aksjen"] = aksjen
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert (not _foer_formene(tekst, grunnlag)) is besto

    def test_regelens_ord_om_kursen_bestaar(self):
        """Ville feilet hvis «på en dag kursen falt», regelens ord for
        interessen, ble stoppet som noe om dagen."""
        svar = kontroller("Det ble handlet mye på en dag kursen falt.", self.GRUNNLAG)
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _eldre(svar), svar.grunner

    @pytest.mark.parametrize("etter", ["Begge falt i dag.", "De steg sammen.", "Den falt også."])
    def test_retningen_etter_ordlyden_stoppes(self, etter):
        """ECH2: ville feilet hvis teksten kunne gjenta eller snu retningen
        med et pronomen etter ordlyden."""
        assert not kontroller(f"{SAMME_VEI} {etter}", self.GRUNNLAG).besto

    @pytest.mark.parametrize(
        "etter, besto",
        [
            ("Derfor er signalet blandet.", False),
            ("Dermed er retningen blandet.", False),
            ("Det forklarer signalet.", False),
            ("Dette henger sammen med signalet.", False),
            ("Det er ikke en del av regelen.", True),
            ("Trenden ga et positivt utslag.", True),
        ],
    )
    def test_ingen_aarsak_rett_etter_ordlyden(self, etter, besto):
        """BH3, VG5, ECH3: dagen forklarer ikke signalet (BH7 i PR #113).
        Ville feilet hvis en slutning eller en kobling til signalet rett
        etter ordlyden besto, eller en vanlig setning etter den ble stoppet."""
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert (not _foer_formene(f"{SAMME_VEI} {etter}", self.GRUNNLAG)) is besto

    @pytest.mark.parametrize(
        "tekst",
        [
            "OSEBX-indeksen steg.",
            "Oslo-børsen steg.",
            "Energisektoren steg i snitt.",
            "Oljebransjen steg.",
            "Aksjemarkedet steg.",
            "Referanseindeksen steg.",
            "OBX var høyere.",
            "Euronext Oslo var sterk.",
            "Mange selskaper var opp.",
            "De fleste selskapene var opp.",
            "Resten av listen var opp.",
            "Flertallet var opp.",
            "Aksjen gikk i samme retning som resten.",
        ],
    )
    def test_sammensatte_ord_og_bindestrek_stoppes(self, tekst):
        """BH2, VG4, ECH4: ville feilet hvis et sammensatt ord, et ord med
        bindestrek eller et ord om lista slapp gjennom."""
        svar = kontroller(tekst, self.GRUNNLAG)
        assert not svar.besto and any(g.startswith("1: om dagen") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        [
            f"{FORKLARING}\n{SAMME_VEI}",
            f"{FORKLARING} {SAMME_VEI.replace(' ', '  ')}",
            f"{FORKLARING} {SAMME_VEI.replace(' hovedindeksen', chr(160) + 'hovedindeksen')}",
            "Aksjen er ikke blant aksjene som grensene er målt på.",
        ],
    )
    def test_ordlyden_med_annet_hvitt_rom_og_merket_bestaar(self, tekst):
        """ECH7, BH7: ville feilet hvis ordlyden etter et linjeskift eller
        med dobbelt eller hardt mellomrom ble stoppet, eller merket med «som»
        ble stoppet som et antall."""
        svar = kontroller(tekst, {**self.GRUNNLAG, "merke": "Utenfor målingen"})
        # Story 10.16: punkt 1-4 (_eldre); punkt 5 stopper setningen som ikke er en form.
        assert not _eldre(svar), svar.grunner
