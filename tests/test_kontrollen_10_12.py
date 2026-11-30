"""Story 10.12: kontrollen av KI-teksten for én aksje fanger tall og råd
utenfor ordlistene - G1 og G2 i kodegjennomgangen av v1, NFR-06, FR-603.

Spesifikasjonen er spec-10-12-kontrollen-fanger-tall-og-raad.md. De sju
setningene er de gjennomgangen prøvde mot ki_kontroll.kontroller 24.11, og
alle sju besto før rettingen. Ingen test kaller en modell eller gjør nettkall
(AD-8), og ingen test leser eller skriver en base.
"""

import re
from datetime import date

import pytest

import ki_kontroll
import ki_visning
import ordvakt
from ki_eksempel import tekst_om_aksjen
from ki_kontroll import AARSAKER, GJETNING, ORDENE, RAAD, kontroller, raad_i, ukjente_ord
from ki_visning import STOPPET_AV_VAKTEN, VIST, bygg_dagsvisning, bygg_ki_visning
from kilogg import Emne
from test_ki_visning import GRUNNLAG, VURDERING, kirad

# Teksten prompten ber om for grunnlaget (ki_eksempel.py), uten modell.
GOD = tekst_om_aksjen(GRUNNLAG)

SJU = (
    "Kursen steg med 3 i dag.",
    "Kursen steg 2 øre.",
    "Kursen ligger 20 over snittet.",
    "Omsetningen er doblet.",
    "Dette er et godt tidspunkt å gå inn i aksjen.",
    "Investorer kan vurdere å øke posisjonen.",
    "Now is a great time to get in.",
)


def _punktene(tekst: str, grunnlag=GRUNNLAG) -> set[str]:
    return {grunn.split(":", 1)[0] for grunn in kontroller(tekst, grunnlag).grunner}


class TestDeSjuSetningene:
    def test_teksten_prompten_ber_om_bestaar(self):
        """Ville feilet hvis rettingen stoppet formene prompten selv gir."""
        svar = kontroller(GOD, GRUNNLAG)
        assert svar.besto, svar.grunner

    @pytest.mark.parametrize("setning", SJU)
    def test_setningen_bestaar_ikke(self, setning):
        """G1 og G2: ville feilet før rettingen, da alle sju besto."""
        svar = kontroller(f"{GOD} {setning}", GRUNNLAG)
        assert not svar.besto, setning
        assert {grunn[0] for grunn in svar.grunner} <= {"2", "3"}, svar.grunner

    @pytest.mark.parametrize("setning", SJU[:4])
    def test_tallene_og_mengdene_stoppes_under_punkt_2(self, setning):
        assert "2" in _punktene(f"{GOD} {setning}"), setning

    @pytest.mark.parametrize("setning", SJU[4:])
    def test_raadene_stoppes_under_punkt_3(self, setning):
        assert "3" in _punktene(f"{GOD} {setning}"), setning

    @pytest.mark.parametrize("setning", SJU)
    def test_visningen_stopper_setningen_i_en_rad_som_besto(self, setning):
        """En rad som besto en eldre kontroll, vises ikke med et råd eller
        et ord utenfor lista. Ville feilet med bare den korte vakta, for de
        tre siste. De fire første har ord utenfor lista eller står igjen
        til kontrollen: visningen prøver ikke tallene."""
        rad = kirad(tekst=f"{GOD} {setning}")
        visning = bygg_ki_visning(rad, VURDERING, andre_har_rader=True)
        if ukjente_ord(setning) or raad_i(setning):
            assert visning.tilstand == STOPPET_AV_VAKTEN, setning
        else:
            assert setning in SJU[:1] + SJU[2:3] and visning.tilstand == VIST, setning


class TestTalletDerRegelenBrukerDet:
    """G1 (D-BH1): regelens faste tall er lov bare der regelen bruker dem."""

    @pytest.mark.parametrize(
        "setning",
        [
            "Trenden ser på snittet for de siste 50 børsdagene.",
            "Trenden ser på snittet for de siste femti børsdagene.",
            "Snittet er MA50.",
            "Vinduet for trenden er 50 dager.",
            "Bevegelsen er sammenlignet med de siste 20 dagene.",
            "Bevegelsen er sammenlignet med de siste tjue dagene.",
            "Signalet har tre sjekker.",
            "Signalet er blandet fordi to av de tre sjekkene ga utslag.",
            "Signalet er blandet fordi 2 av de 3 sjekkene ga utslag.",
            "Styrken er 2.",
            "Styrken er to av tre.",
        ],
    )
    def test_tallet_paa_plassen_sin_bestaar(self, setning):
        svar = kontroller(setning, GRUNNLAG)
        assert not [grunn for grunn in svar.grunner if grunn.startswith("2:")], svar.grunner

    @pytest.mark.parametrize(
        "setning",
        [
            "Kursen steg med 3 i dag.",
            "Kursen steg med tre i dag.",
            "Kursen ligger 20 over snittet.",
            "Kursen ligger tjue over snittet.",
            "Kursen ligger 50 under snittet.",
            "Kursen er 2.",
            "Det ble handlet 3 ganger mer enn vanlig.",
            "Kursen steg med 2 i dag.",
            "Aksjen steg 20.",
        ],
    )
    def test_tallet_et_annet_sted_stoppes(self, setning):
        """Ville feilet før rettingen: 2, 3, 20 og 50 var lov hvor som helst,
        og styrken (2 i grunnlaget her) også."""
        grunner = kontroller(setning, GRUNNLAG).grunner
        assert any(grunn.startswith("2: tallet") and "der regelen bruker det" in grunn for grunn in grunner), grunner

    @pytest.mark.parametrize("ord_", ["doblet", "fordoblet", "halvert", "øre", "millioner", "milliarder", "mrd"])
    def test_mengder_og_enheter_stoppes(self, ord_):
        grunner = kontroller(f"Omsetningen er {ord_}.", GRUNNLAG).grunner
        assert any(grunn.startswith("2: «") for grunn in grunner), grunner

    def test_vinduet_for_samme_vei_bare_med_moensteret(self):
        """5 er et vindu bare når grunnlaget har mønster 2, som før."""
        grunner = kontroller("Vi ser på de siste 5 børsdagene.", GRUNNLAG).grunner
        assert any(grunn.startswith("2: tallet «5»") for grunn in grunner), grunner


class TestOrdeneTekstenKanBruke:
    """G2 (D-BH2): et råd uten ord fra RAAD består ikke, heller ikke på
    engelsk, fordi teksten bare kan bruke ordene i ORDENE."""

    @pytest.mark.parametrize(
        "setning",
        [
            "Dette er et godt tidspunkt å gå inn i aksjen.",
            "Investorer kan vurdere å øke posisjonen.",
            "Now is a great time to get in.",
            "This stock looks cheap right now.",
            "Aksjen ser billig ut nå.",
            "Det kan lønne seg å vente.",
            "Vær forsiktig med denne aksjen.",
            "Signalet er sterkt, så grip sjansen.",
            "Ta gevinsten mens du kan.",
        ],
    )
    def test_raad_uten_ord_fra_lista_stoppes(self, setning):
        grunner = kontroller(f"{GOD} {setning}", GRUNNLAG).grunner
        assert any(grunn.startswith("3: ordet «") for grunn in grunner), grunner

    def test_hvert_ukjent_ord_staar_en_gang(self):
        assert ukjente_ord("Billig, billig, BILLIG og dyrt.") == ["billig", "dyrt"]

    def test_usynlige_tegn_skjuler_ikke_et_ord(self):
        """Ville feilet hvis et ord ble delt av en myk bindestrek og slapp
        gjennom som to kjente ord, eller ikke ble lest."""
        assert ukjente_ord("bil­lig") == ["billig"]
        assert ukjente_ord("kur​sen") == []

    def test_tall_og_tegn_er_ikke_ord(self):
        assert ukjente_ord("MA50, 20 og 3 – «Trenden».") == []

    def test_navn_er_ikke_blant_ordene(self):
        """Grunnlaget har ingen navn, så et navn i teksten er ikke fra det."""
        assert ukjente_ord("Signalet for Equinor er positivt.") == ["equinor"]

    def test_ingen_ord_i_lista_er_et_raad_eller_en_gjetning(self):
        """Ville feilet hvis et ord kontrollen eller vakta stopper, ble lagt
        i lista over ord teksten kan bruke."""
        for ord_ in sorted(ORDENE):
            assert not ordvakt._RAAD.search(ord_), ord_
            assert not ki_kontroll._GJETNING.search(ord_), ord_
            assert not ki_visning._VAKT.search(ord_), ord_
            assert not ki_kontroll._EGET_MOENSTER.search(ord_), ord_

    def test_lista_er_smaa_bokstaver_uten_tall(self):
        assert all(ord_ == ord_.lower() and re.fullmatch(r"[^\W\d_]+", ord_) for ord_ in ORDENE)

    def test_formene_prompten_gir_bruker_bare_ordene(self):
        """Ville feilet hvis en form i ki_eksempel.py fikk et ord som ikke
        står i lista: da stoppet kontrollen teksten prompten ber om."""
        for trend in (-1, 0, 1):
            for bevegelse in (-1, 0, 1):
                for interesse in (-1, 0, 1):
                    grunnlag = {"trend": trend, "bevegelse": bevegelse, "interesse": interesse, "merke": "x"}
                    assert ukjente_ord(tekst_om_aksjen(grunnlag)) == [], grunnlag


# Et eksempel for hvert mønster i listene (D-VG1): et nytt mønster uten
# eksempel feller test_hvert_moenster_har_et_eksempel.
EKSEMPLER = {
    r"kjøp": "kjøper",
    r"selg": "selger",
    r"salgs": "salgspress",
    r"anbefal": "anbefaler",
    r"bør\b": "bør",
    r"råd\b": "råd",
    r"rådgiv": "rådgiver",
    r"investerings\w*": "investeringscase",
    r"alternativ for investorer": "alternativ for investorer",
    r"kursmål": "kursmålet",
    r"behold": "beholde",
    r"hold(?:e|er)?\b": "holder",
    r"oppside": "oppsiden",
    r"nedside": "nedsiden",
    r"undervurdert": "undervurdert",
    r"overvurdert": "overvurdert",
    r"attraktiv": "attraktivt",
    r"buy\b": "buy",
    r"sell\b": "sell",
    r"should\b": "should",
    r"verdt": "verdt",
    r"følg\w*\s+med": "følges med",
    r"fulgt\w*\s+med": "fulgte med",
    r"trolig": "trolig",
    r"sannsynlig": "sannsynligvis",
    r"kan tyde på": "kan tyde på",
    r"tyder på": "tyder på",
    r"forvent": "forventes",
    r"ventes": "ventes",
    r"antyde": "antyder",
    r"skyld(?:es|tes)": "skyldtes",
    r"på grunn av": "på grunn av",
    r"grunnet": "grunnet",
    r"som følge av": "som følge av",
    r"drevet av": "drevet av",
    r"kanskje": "kanskje",
    r"mulig": "muligens",
    r"vil (?:fortsette|stige|falle|øke|synke)": "vil synke",
    r"kommer til å": "kommer til å",
    r"spår": "spår",
    r"prognose": "prognosen",
    r"neste (?:dag|uke|måned|børsdag)": "neste børsdag",
    r"i morgen": "i morgen",
    r"fremover": "fremover",
    r"framover": "framover",
    r"kommende": "kommende",
    r"kan bety": "kan bety",
    r"indikerer": "indikerer",
    r"tegn på": "tegn på",
    r"likely\b": "likely",
    r"due to\b": "due to",
    r"expected\b": "expected",
    r"vil\b": "vil",
    r"nyhet": "nyheter",
    r"kontrakt": "kontrakten",
    r"kvartal": "kvartalet",
    r"rapport": "rapporten",
    r"oppkjøp": "oppkjøpet",
    r"fusjon": "fusjonen",
    r"emisjon": "emisjonen",
    r"utbytte": "utbyttet",
    r"børsmelding": "børsmeldingen",
    r"rente": "renten",
    r"oljepris": "oljeprisen",
}


class TestHvertOrdILlistene:
    """D-VG1: flere ord i listene hadde ingen test."""

    def test_hvert_moenster_har_et_eksempel(self):
        assert set(EKSEMPLER) == set(RAAD + GJETNING + AARSAKER)

    @pytest.mark.parametrize("moenster", RAAD)
    def test_hvert_raad_stoppes_under_punkt_3(self, moenster):
        """Ville feilet hvis mønsteret ble tatt ut av RAAD: da sto bare
        ordlista igjen, og grunnen var en annen."""
        eksempel = EKSEMPLER[moenster]
        grunner = kontroller(f"{GOD} Aksjen {eksempel} nå.", GRUNNLAG).grunner
        assert any(grunn.startswith("3: «") for grunn in grunner), (moenster, grunner)
        assert raad_i(f"Aksjen {eksempel} nå.")

    @pytest.mark.parametrize("moenster", GJETNING + AARSAKER)
    def test_hver_gjetning_stoppes_under_punkt_4(self, moenster):
        eksempel = EKSEMPLER[moenster]
        grunner = kontroller(f"{GOD} Aksjen {eksempel} nå.", GRUNNLAG).grunner
        assert any(grunn.startswith("4: «") for grunn in grunner), (moenster, grunner)


class TestVisningen:
    """D-AA3: visningen stopper det kontrollen stopper under punkt 3."""

    def test_kontrollen_og_visningen_bruker_de_samme_listene(self):
        """Ville feilet hvis kontrollen fikk sin egen liste ved siden av den
        visningen leser."""
        assert ki_kontroll.ORDENE is ordvakt.ORDENE and ki_kontroll.RAAD is ordvakt.RAAD
        assert ki_visning.ukjente_ord is ordvakt.ukjente_ord and ki_visning.raad_i is ordvakt.raad_i

    def test_teksten_prompten_ber_om_vises(self):
        visning = bygg_ki_visning(kirad(tekst=GOD), VURDERING, andre_har_rader=True)
        assert visning.tilstand == VIST and visning.tekst == GOD

    @pytest.mark.parametrize("eksempel", [EKSEMPLER[m] for m in RAAD])
    def test_en_rad_som_besto_med_et_raad_vises_ikke(self, eksempel):
        """Rader som besto før 11.11, har «verdt» og «følg med» uprøvd.
        Ville feilet med bare «kjøp», «selg» og «anbefal» i vakta."""
        rad = kirad(tekst=f"{GOD} Aksjen {eksempel} nå.")
        assert bygg_ki_visning(rad, VURDERING, andre_har_rader=True).tilstand == STOPPET_AV_VAKTEN

    def test_raden_i_loggen_endres_ikke(self):
        """AD-7: visningen leser raden og skriver ingenting."""
        rad = kirad(tekst=f"{GOD} Now is a great time to get in.")
        foer = (rad.tekst, rad.besto, rad.grunn)
        bygg_ki_visning(rad, VURDERING, andre_har_rader=True)
        assert (rad.tekst, rad.besto, rad.grunn) == foer and rad.besto

    def test_teksten_om_dagen_med_et_raad_vises_ikke(self):
        """Teksten om dagen har navn, så bare lista over råd gjelder der."""
        grunnlag = {"antall": 15}
        dag = date(2026, 10, 30)

        def rad(tekst):
            return kirad(dato=dag, emne=Emne.dagen(dag), grunnlag=grunnlag, tekst=tekst, promptversjon="dag-3")

        assert bygg_dagsvisning(rad("Equinor steg."), grunnlag).vist
        assert not bygg_dagsvisning(rad("Equinor steg, og er verdt å følge."), grunnlag).vist
        assert not bygg_dagsvisning(rad("Equinor steg. You should look."), grunnlag).vist
