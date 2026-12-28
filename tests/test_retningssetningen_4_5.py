"""Story 4.5: appen skriver setningene om dem som skilte seg ut, hovedindeksen og
«bedre enn indeksen» ferdige, promptversjon dag-6 (gruppens svar 23.12 kl. 13:10
og 13:18, spec-4-5-retningssetningen-ferdig.md).

Funksjonene hentes fra ki_dagen med getattr, så hver test feiler for seg før
koden finnes. Ingen test kaller en modell eller gjør nettkall (AD-8), og ingen
test leser data/db/ose.db (regel 22).
"""

import json
import re

import pytest

import ki_dagen
import test_ki_dagen
from ki_dagen import BRANSJEFORMEN, kontroller_dagen, lag_dagsprompt, reglene
from ki_eksempel import EksempelModell, tekst_om_dagen
from ki_oppsett import _DAGENS_FORMER, BOERSEN, SKILTE_SEG_UT
from test_ferdige_setninger_4_4 import DAGEN, DAGEN_MED_ALT, uten
from test_ki_dagen import KONTROLLAVTRYKK, bare_avtrykkets_python, kontrollens_avtrykk, kontrollens_deler


def _funksjon(navn: str):
    return getattr(ki_dagen, navn)


def _skilte(positiv: int, negativ: int, blandet: int) -> dict:
    return {
        **DAGEN,
        "skilte_seg_ut": positiv + negativ + blandet,
        "skilte_seg_ut_positiv": positiv,
        "skilte_seg_ut_negativ": negativ,
        "skilte_seg_ut_blandet": blandet,
    }


# AK1-AK9: (positiv, negativ, blandet) og setningen appen skriver.
SETNINGENE = {
    "AK1": ((1, 4, 3), "8 skilte seg ut: 1 med positiv retning, 4 negativ og 3 blandet."),
    "AK2": ((2, 0, 1), "3 skilte seg ut: 2 med positiv retning og 1 blandet."),
    "AK3": ((0, 3, 1), "4 skilte seg ut: 3 med negativ retning og 1 blandet."),
    "AK4": ((4, 2, 0), "6 skilte seg ut: 4 med positiv retning og 2 negativ."),
    "AK5": ((2, 0, 0), "2 skilte seg ut: 2 med positiv retning."),
    "AK6": ((0, 0, 5), "5 skilte seg ut: 5 med blandet retning."),
    "AK7": ((0, 1, 0), "1 skilte seg ut: 1 med negativ retning."),
    "AK8": ((1, 1, 1), "3 skilte seg ut: 1 med positiv retning, 1 negativ og 1 blandet."),
    "AK9": ((0, 0, 0), "Ingen aksjer skilte seg ut."),
}

# Grunnlagene fra 4.4 og 8.54, med og uten feltene som kan mangle.
GRUNNLAGENE = {
    "DAGEN": DAGEN,
    "DAGEN_MED_ALT": DAGEN_MED_ALT,
    "uten hovedindeksen": uten(DAGEN_MED_ALT, "hovedindeksen"),
    "uten bedre_enn_indeksen": uten(DAGEN_MED_ALT, "bedre_enn_indeksen", "med_kurs"),
    "uten mest": uten(DAGEN_MED_ALT, "bransje_mest_opp", "bransje_mest_ned"),
    "uten navnene": uten(DAGEN_MED_ALT, "skilte_seg_ut_navn", "skilte_seg_ut_andre"),
    # Story 8.56 (AK5 i gjennomgangen av 4.5): grunnlagene i PROMPTENE i
    # tests/test_smaa_rettinger_8_54.py som manglet her, som AK13 krever.
    **{
        f"uten {felt}": uten(DAGEN_MED_ALT, felt)
        for felt in (
            "skilte_seg_ut_vanlig",
            "hovedindeksen_uka",
            "bransje_mest_opp",
            "bransje_mest_ned",
            "skilte_seg_ut_navn",
            "skilte_seg_ut_andre",
        )
    },
    **{ak: _skilte(*tall) for ak, (tall, _setning) in SETNINGENE.items()},
}

_NULL = re.compile(r"(?<![\d])0\s+(?:med\s+)?(?:positiv|negativ|blandet)", re.IGNORECASE)


def _former(overskrift: str) -> list[re.Pattern]:
    return [form for o, form in _DAGENS_FORMER if o == overskrift]


# --- AK1-AK11: setningen om dem som skilte seg ut ------------------------------


class TestSetningenOmSkilte:
    @pytest.mark.parametrize("ak", sorted(SETNINGENE))
    def test_setningen(self, ak):
        """AK1-AK9: ville feilet hvis appen tok med en retning med 0, bøyde
        annerledes eller manglet setningen."""
        tall, forventet = SETNINGENE[ak]
        assert _funksjon("setning_om_skilte")(_skilte(*tall)) == forventet

    @pytest.mark.parametrize("ak", sorted(SETNINGENE))
    def test_setningen_bestaar_og_deles(self, ak):
        """AK10: ville feilet hvis kontrollen stoppet setningen appen skriver,
        eller delingen ikke kjente den under «Skilte seg ut»."""
        g = _skilte(*SETNINGENE[ak][0])
        setning = _funksjon("setning_om_skilte")(g)
        svar = kontroller_dagen(setning, g)
        assert svar.besto and svar.grunner == (), svar.grunner
        assert any(form.fullmatch(setning) for form in _former(SKILTE_SEG_UT)), setning

    @pytest.mark.parametrize("ak", sorted(SETNINGENE))
    def test_eksempelteksten_bruker_setningen(self, ak):
        """AK11: ville feilet hvis eksempelskriveren og prompten hadde hver sin
        form, så reserveteksten og KI-teksten kunne skille seg."""
        g = _skilte(*SETNINGENE[ak][0])
        assert _funksjon("setning_om_skilte")(g) in tekst_om_dagen(g)

    def test_setningen_finnes_alltid(self):
        """Spesifikasjonen: setningen gir aldri None, fordi skilte_seg_ut
        alltid er i grunnlaget."""
        for navn, g in GRUNNLAGENE.items():
            assert _funksjon("setning_om_skilte")(g), navn


# --- AK12-AK17: REGLER_DAGEN og dag-6 ------------------------------------------


class TestReglene:
    @pytest.mark.parametrize("navn", sorted(GRUNNLAGENE))
    def test_setningen_staar_ferdig_i_reglene(self, navn):
        """AK12: ville feilet med formen med ‹ › for retningene, eller med
        regelen om å ta bare med retningene med minst én aksje."""
        g = GRUNNLAGENE[navn]
        regler = reglene(g)
        assert f"  - «{_funksjon('setning_om_skilte')(g)}»\n" in regler, regler
        assert "Ta bare med retningene" not in regler
        assert "‹skilte_seg_ut" not in regler

    @pytest.mark.parametrize("navn", sorted(GRUNNLAGENE))
    def test_ingen_retning_med_0_i_prompten(self, navn):
        """AK13: ville feilet hvis prompten viste en retning med 0, eller en
        form med alle tre retningene, som modellen kopierte med 0 (22.12)."""
        g = GRUNNLAGENE[navn]
        regler = lag_dagsprompt(g).partition("\nOpplysningene:\n")[0]
        assert not _NULL.search(regler), regler
        linja = next(linje for linje in regler.splitlines() if "skilte seg ut" in linje and linje.startswith("  - «"))
        for felt, ord_ in (
            ("skilte_seg_ut_positiv", "positiv"),
            ("skilte_seg_ut_negativ", "negativ"),
            ("skilte_seg_ut_blandet", "blandet"),
        ):
            if not g[felt]:
                assert ord_ not in linja, linja

    def test_rekkefoelgen_er_den_samme(self):
        """AK14: ville feilet hvis setningene byttet plass i lista over formene."""
        g = DAGEN_MED_ALT
        regler = reglene(g)
        setningene = [
            _funksjon("setning_om_indeksen")(g),
            ki_dagen.setning_om_uka(g),
            _funksjon("setning_om_bedre")(g),
            _funksjon("setning_om_skilte")(g),
            ki_dagen.setning_om_vanlig(g),
        ]
        plassene = [regler.index(f"«{s}»") for s in setningene]
        plassene += [regler.index("- Om navnene skriver du formen")]
        plassene += [regler.index(f"«{ki_dagen.setning_om_mest_opp(g)}»")]
        plassene += [regler.index(f"«{ki_dagen.setning_om_mest_ned(g)}»")]
        assert plassene == sorted(plassene), plassene

    def test_feltene_staar_i_opplysningene(self):
        """AK15: ville feilet hvis feltene for retningene ble tatt ut av
        grunnlaget, så forsiden ikke kunne sammenligne raden (FR-607)."""
        prompt = lag_dagsprompt(DAGEN_MED_ALT)
        opplysningene = json.loads(prompt.split("\nOpplysningene:\n", 1)[1].split("\n", 1)[0])
        assert opplysningene == json.loads(json.dumps(DAGEN_MED_ALT))
        for felt in ("skilte_seg_ut", "skilte_seg_ut_positiv", "skilte_seg_ut_negativ", "skilte_seg_ut_blandet"):
            assert felt in opplysningene

    def test_versjonen_er_dag_6(self):
        """AK16: ville feilet uten ny versjon for den nye prompten."""
        assert ki_dagen.DAGSPROMPTVERSJON == "dag-6"
        assert "dag-6" in test_ki_dagen.AVTRYKK
        assert test_ki_dagen.AVTRYKK["dag-5"] == "e1cd27e5690c0cb654a702f524cde054c10f102ebeeba9eb12598cfc995cac40"

    @pytest.mark.parametrize("navn", ["setning_om_skilte", "setning_om_indeksen", "setning_om_bedre"])
    def test_avtrykket_tar_med_de_nye_funksjonene(self, navn, monkeypatch):
        """AK16: ville feilet hvis en endring i en av de nye setningene ikke ga
        ny versjon.

        Rettet 2026-12-27 (story 8.56, TH2 i gjennomgangen av 4.5): testen lette
        etter navnet i kildeteksten til promptens_avtrykk, og besto også om det
        bare sto i en kommentar. Nå byttes funksjonen ut, og avtrykket skal endres."""

        def en_annen(grunnlag):
            return "En annen setning."

        foer = test_ki_dagen.promptens_avtrykk()
        monkeypatch.setattr(ki_dagen, navn, en_annen)
        assert test_ki_dagen.promptens_avtrykk() != foer, f"promptens_avtrykk tar ikke med {navn}"

    @pytest.mark.parametrize("navn", sorted(GRUNNLAGENE))
    def test_eksempelmodellen_virker_med_dag_6(self, navn):
        """AK17: ville feilet hvis eksempelmodellen ikke kunne lese prompten
        for dag-6, eller teksten den skriver, ikke besto."""
        g = GRUNNLAGENE[navn]
        svar = EksempelModell().lag_tekst(lag_dagsprompt(g))
        assert svar.tekst == tekst_om_dagen(g)
        kontroll = kontroller_dagen(svar.tekst, g)
        assert kontroll.besto, kontroll.grunner


# --- AK18-AK21: kontrollen blir ikke løsere ------------------------------------


class TestKontrollen:
    @pytest.mark.parametrize(
        "tekst",
        [
            "2 skilte seg ut: 2 med positiv retning, 0 negativ og 0 blandet.",
            "2 skilte seg ut: 0 med negativ retning og 2 positiv.",
            "2 skilte seg ut: 2 med positiv retning og 0 blandet.",
        ],
    )
    def test_en_retning_med_0_stoppes(self, tekst):
        """AK18: ville feilet hvis «0 ‹retning›» besto, også når grunnlaget har 0."""
        svar = kontroller_dagen(tekst, _skilte(2, 0, 0))
        assert not svar.besto
        assert any("en retning uten aksjer tas ikke med" in g for g in svar.grunner), svar.grunner

    def test_0_med_positiv_retning_stoppes(self):
        """AK18 for positiv (story 8.56, AK5 i gjennomgangen av 4.5): ville
        feilet hvis «0 med positiv retning» besto når grunnlaget har 0 positiv."""
        svar = kontroller_dagen("2 skilte seg ut: 0 med positiv retning og 2 negativ.", _skilte(0, 2, 0))
        assert not svar.besto
        assert any("en retning uten aksjer tas ikke med" in g for g in svar.grunner), svar.grunner

    def test_grunnlagene_dekker_promptene(self):
        """AK13 (story 8.56, AK5 i gjennomgangen av 4.5): ville feilet hvis et
        grunnlag i PROMPTENE manglet i GRUNNLAGENE. «en retning med 0» er AK2."""
        from test_smaa_rettinger_8_54 import PROMPTENE

        mangler = set(PROMPTENE) - set(GRUNNLAGENE) - {"en retning med 0"}
        assert not mangler, mangler
        assert "AK2" in GRUNNLAGENE

    def test_feil_tall_stoppes(self):
        """AK19: ville feilet hvis et feil tall ved skilte_seg_ut eller en
        retning besto."""
        svar = kontroller_dagen("3 skilte seg ut: 3 med positiv retning.", _skilte(2, 0, 0))
        assert "2: tallet «3» ved skilte_seg_ut" in svar.grunner
        assert "2: tallet «3» ved skilte_seg_ut_positiv" in svar.grunner

    def test_en_retning_som_mangler_stoppes_ikke(self):
        """AK20: kontrollen sjekker tallene som står, ikke at alle retningene er
        med (gruppens svar 23.12, spørsmål 5: nei nå, ført i issues.md). Testen
        feiler hvis det endres, så endringen blir et valg."""
        assert kontroller_dagen("3 skilte seg ut: 2 med positiv retning.", _skilte(2, 0, 1)).besto

    def test_raad_gjetning_og_oppdiktede_opplysninger_stoppes(self):
        """AK21: ville feilet hvis punkt 1, 3 eller 4 i FR-603 ble løsere."""
        g = _skilte(2, 0, 1)
        setning = "3 skilte seg ut: 2 med positiv retning og 1 blandet."
        raad = kontroller_dagen(setning + " Du bør kjøpe.", g)
        assert not raad.besto and any(x.startswith("3:") for x in raad.grunner), raad.grunner
        gjetning = kontroller_dagen(setning + " Det var trolig en nyhet.", g)
        assert not gjetning.besto and any(x.startswith("4:") for x in gjetning.grunner), gjetning.grunner
        mest = kontroller_dagen(setning + " I snitt steg energi mest av bransjene med minst to aksjer.", g)
        assert not mest.besto and any("bransje_mest_opp mangler" in x for x in mest.grunner), mest.grunner


# --- AK22-AK24: versjonen viser hvilken kontroll som gjaldt (E3) ---------------


class TestKontrollensVersjon:
    @bare_avtrykkets_python
    def test_kontrollen_foelger_versjonen(self):
        """AK22: ville feilet med en endring i kontrollen for dagen uten ny
        DAGSPROMPTVERSJON. Da viser ikke raden hvilken kontroll som gjaldt,
        som 21.12 og 22.12, som begge har dag-5.

        Rettet 2026-12-23 (AK2 i gjennomgangen, gruppens svar kl. 21:36): testen
        sier hva som mangler, i stedet for en KeyError."""
        versjon = ki_dagen.DAGSPROMPTVERSJON
        assert versjon in KONTROLLAVTRYKK, (
            f"{versjon} har ingen verdi i KONTROLLAVTRYKK i tests/test_ki_dagen.py. Regn den med "
            "kontrollens_avtrykk() og legg den inn sammen med den nye versjonen (E3)."
        )
        assert kontrollens_avtrykk() == KONTROLLAVTRYKK[versjon], (
            f"Kontrollen for dagen er endret uten ny DAGSPROMPTVERSJON ({versjon}). Gi prompten ny versjon (E3)."
        )

    def test_avtrykket_dekker_det_kontrollen_bruker(self):
        """AK22: ville feilet hvis avtrykket ikke tok med mønstrene, listene og
        hjelpefunksjonene kontrollen bruker, også dem fra ki_kontroll.py."""
        deler = kontrollens_deler("ki_dagen", "kontroller_dagen")
        for start in (
            "ki_dagen: def kontroller_dagen(",
            "ki_dagen: def _navnene(",
            "ki_dagen: _F_RETNING =",
            "ki_dagen: BINDEORD =",
            "ki_dagen: _TEGN =",
            "ki_kontroll: _RAAD =",
            "ki_kontroll: RAAD =",
            "ki_kontroll: def normaliser(",
        ):
            assert any(d.startswith(start) for d in deler), start

    def test_en_kommentar_gir_ikke_ny_versjon(self):
        """AK22: avtrykket er regnet av koden uten kommentarer og docstringer."""
        deler = "\n".join(kontrollens_deler("ki_dagen", "kontroller_dagen"))
        assert "#" not in deler.replace("'#'", "").replace('"#"', "")
        assert "De fire punktene i FR-603" not in deler

    def test_8_38_laaser_ikke_kontrollen_lenger(self):
        """AK23: én test av kontrollen for dagen. KONTROLLER_DAGEN i
        test_ki_oppsettet_8_38.py er erstattet av KONTROLLAVTRYKK."""
        import test_ki_oppsettet_8_38

        assert not hasattr(test_ki_oppsettet_8_38, "KONTROLLER_DAGEN")

    def test_versjonsteksten_sier_hva_dag_5_hadde(self):
        """AK24: ville feilet hvis versjonsteksten ikke sa at dag-5 hadde to
        kontroller, før og fra 22.12."""
        tekst = " ".join(ki_dagen.__doc__.split())
        assert "dag-6" in tekst and "22.12" in tekst and "1ca41a82" in tekst


# --- Gruppens svar 23.12 kl. 13:48: regelen om ‹ › bare med BRANSJEFORMEN ------


class TestInnsettingen:
    def test_uten_bransjeformen_ingen_regel_om_aa_sette_inn(self):
        """Ville feilet hvis reglene ba modellen sette inn tall i ‹ › når ingen
        form i prompten har dem."""
        regler = reglene(DAGEN_MED_ALT)
        assert BRANSJEFORMEN not in regler
        assert "Sett inn tallene" not in regler and "Setningene uten ‹ ›" not in regler
        assert "Setningene er ferdige: dem skriver du ordrett" in regler

    def test_med_bransjeformen_staar_regelen(self):
        """Ville feilet hvis regelen om ‹ › forsvant når BRANSJEFORMEN står,
        der modellen setter inn bransjen og tallene."""
        regler = reglene(uten(DAGEN_MED_ALT, "bransje_mest_opp", "bransje_mest_ned"))
        assert BRANSJEFORMEN in regler
        assert (
            "Sett inn tallene og ordene for feltene i ‹ ›. Setningene uten ‹ › er ferdige: dem skriver du ordrett"
            in regler
        )

    @pytest.mark.parametrize("navn", ["INNSETTINGEN", "UTEN_INNSETTING"])
    def test_avtrykket_tar_med_begge_ordlydene(self, navn, monkeypatch):
        """Ville feilet hvis en endring i ordlyden uten ‹ › ikke ga ny versjon.

        Rettet 2026-12-27 (story 8.56, TH2 i gjennomgangen av 4.5): som testen
        over, ordlyden endres, og avtrykket skal endres."""
        foer = test_ki_dagen.promptens_avtrykk()
        monkeypatch.setattr(ki_dagen, navn, getattr(ki_dagen, navn) + " Endret.")
        assert test_ki_dagen.promptens_avtrykk() != foer, f"promptens_avtrykk tar ikke med {navn}"


# --- AK25-AK32: hovedindeksen og «bedre enn indeksen» ---------------------------


class TestIndeksenOgBedre:
    @pytest.mark.parametrize(
        "verdi, forventet",
        [
            ("steg", "Hovedindeksen steg tirsdag."),
            ("falt", "Hovedindeksen falt tirsdag."),
            ("uendret", "Hovedindeksen var uendret tirsdag."),
        ],
    )
    def test_setningen_om_indeksen(self, verdi, forventet):
        """AK25-AK27."""
        assert _funksjon("setning_om_indeksen")({**DAGEN, "hovedindeksen": verdi}) == forventet

    def test_uten_hovedindeksen(self):
        """AK28: ville feilet hvis reglene viste formen eller feltet uten feltet."""
        g = uten(DAGEN_MED_ALT, "hovedindeksen")
        assert _funksjon("setning_om_indeksen")(g) is None
        regler = reglene(g)
        assert "Hovedindeksen steg" not in regler and "Hovedindeksen falt" not in regler
        assert "- hovedindeksen:" not in regler and "‹ukedag›" not in regler

    def test_setningen_om_bedre(self):
        """AK29."""
        g = {**DAGEN, "bedre_enn_indeksen": 10, "med_kurs": 15}
        assert _funksjon("setning_om_bedre")(g) == "10 av 15 aksjer gjorde det bedre enn indeksen."

    def test_uten_bedre_enn_indeksen(self):
        """AK30: ville feilet hvis reglene viste formen eller feltene uten feltet."""
        g = uten(DAGEN_MED_ALT, "bedre_enn_indeksen", "med_kurs")
        assert _funksjon("setning_om_bedre")(g) is None
        regler = reglene(g)
        assert "gjorde det bedre enn indeksen" not in regler
        assert "- bedre_enn_indeksen og med_kurs:" not in regler and "‹med_kurs›" not in regler

    @pytest.mark.parametrize("navn", sorted(GRUNNLAGENE))
    def test_ingen_plassholder_med_tall_igjen(self, navn):
        """AK31: ville feilet hvis en form med tall eller retning sto med ‹ ›.
        Bare BRANSJEFORMEN har dem, fordi modellen der velger bransjen."""
        prompt = lag_dagsprompt(GRUNNLAGENE[navn]).replace(BRANSJEFORMEN, "")
        assert re.findall(r"‹\w+›", prompt.partition("\nOpplysningene:\n")[0]) == []

    @pytest.mark.parametrize(
        "g",
        [
            {**DAGEN, "hovedindeksen": "steg"},
            {**DAGEN, "hovedindeksen": "falt"},
            {**DAGEN, "hovedindeksen": "uendret"},
            {**DAGEN, "bedre_enn_indeksen": 10, "med_kurs": 15},
        ],
    )
    def test_setningene_bestaar_og_deles(self, g):
        """AK32: ville feilet hvis kontrollen stoppet setningene, eller
        delingen ikke kjente dem under «Børsen»."""
        for setning in (_funksjon("setning_om_indeksen")(g), _funksjon("setning_om_bedre")(g)):
            svar = kontroller_dagen(setning, g)
            assert svar.besto, (setning, svar.grunner)
            assert any(form.fullmatch(setning) for form in _former(BOERSEN)), setning


# --- BL1 i gjennomgangen av 4.5 (gruppens svar 23.12 kl. 21:36) ---------------


class TestRetningeneIAvtrykket:
    def test_retningene_er_med_i_avtrykket(self, monkeypatch):
        """BL1: ville feilet hvis en endring i _RETNINGENE, rekkefølgen eller et
        ord, endret setningen i prompten uten å endre promptavtrykket i testene
        og i demo_ki.py, så to ulike prompter fikk versjonen dag-6."""
        import demo_ki

        g = GRUNNLAGENE["AK8"]
        foer = (test_ki_dagen.promptens_avtrykk(), demo_ki.dagens_promptavtrykk(), lag_dagsprompt(g))
        monkeypatch.setattr(ki_dagen, "_RETNINGENE", tuple(reversed(ki_dagen._RETNINGENE)))
        etter = (test_ki_dagen.promptens_avtrykk(), demo_ki.dagens_promptavtrykk(), lag_dagsprompt(g))
        assert foer[2] != etter[2], "endringen i _RETNINGENE skal endre prompten"
        assert foer[0] == foer[1]
        assert foer[0] != etter[0], "promptens_avtrykk i tests/test_ki_dagen.py tar ikke med _RETNINGENE"
        assert foer[1] != etter[1], "dagens_promptavtrykk i src/demo_ki.py tar ikke med _RETNINGENE"
