"""Tester for markedsoversikten. Ingen nettverk, ingen filer.

Seriene bygges i minnet, saa hver test kan beskrive noeyaktig den situasjonen
den vil proeve. Story 2.2b: oversikten faar en Oversiktspost per aksje og
viser raden i vurdering. post() lager posten med det vurder() gir for
serien, slik hentekommandoen skriver det, saa testene proever det sidene
viser, ikke en omregning.
"""

from datetime import date, datetime, timedelta, timezone

import pytest

import boersdag
from kursdata import Aksje, Kursrad
from markedsoversikt import (
    ETTER_I_DAG,
    GRUNNTEKST,
    IKKE_BOERSDAG,
    IKKE_VURDERT,
    RETNINGSVISNING,
    bygg_oversikt,
    bygg_rad,
    eldre_enn_nyeste,
    endring_i_prosent,
    norsk_tid,
    sidens_dato,
    sidens_tidsstempel,
    uten_kurser,
)
from oversiktsdata import Oversiktspost
from signalberegning import BLANDET, INGEN, NEGATIV, POSITIV, Parametre, vurder
from tilstand import Art
from vurderingsdata import Grunn, Vurdering

EQNR = Aksje("EQNR", "EQNR.OL", "Equinor", "Energi")
DNB = Aksje("DNB", "DNB.OL", "DNB Bank", "Finans")

# Korte vinduer, slik signalberegningstestene gjoer det. Da trengs 6 rader.
KORT = Parametre(ma_vindu=5, volatilitet_vindu=3, volum_vindu=3)


HENTET = datetime(2026, 9, 21, 15, 40, tzinfo=timezone.utc)


def serie(kurser, volumer=None, fra_dato=1, slutt=None):
    """Kursrader med stigende datoer. Volum er likt naar det ikke betyr noe.

    kurser er den justerte serien. slutt er den ujusterte, og er lik den
    justerte naar testen ikke sier noe annet.
    """
    volumer = volumer or [1000] * len(kurser)
    slutt = slutt or kurser
    return [
        Kursrad(
            dato=date(2026, 9, fra_dato) + timedelta(days=i),
            slutt=ujustert,
            justert_slutt=kurs,
            volum=volum,
        )
        for i, (kurs, ujustert, volum) in enumerate(zip(kurser, slutt, volumer))
    ]


# Etter alle testseriene, saa ingen dato er etter i dag.
IDAG = date(2026, 12, 31)

_VURDER = object()


def post(aksje, rader, p=KORT, hentet=HENTET, innhold=_VURDER) -> Oversiktspost:
    """Posten Oversiktsleser ville gitt. innhold er som standard det vurder()
    gir for serien paa nyeste dag, slik hentekommandoen skrev det."""
    if innhold is _VURDER:
        innhold = vurder(rader, rader[-1].dato, p) if rader else None
    return Oversiktspost(
        aksje=aksje,
        nyeste=rader[-1] if rader else None,
        forrige=rader[-2] if len(rader) > 1 else None,
        hentet=hentet if rader else None,
        innhold=innhold,
    )


def lager(serier: dict[str, list[Kursrad]], p=KORT) -> list[Oversiktspost]:
    """Postene for seriene, i rekkefoelgen de er gitt, slik aksje gir dem."""
    return [post(AKSJER[symbol], rader, p) for symbol, rader in serier.items()]


AKSJER = {"EQNR": EQNR, "DNB": DNB}


def boersdager(kurser) -> list[Kursrad]:
    """Kursrader paa boersdager som slutter fredag 02.10.2026, mandag til
    fredag uten helg i mellom naar de er fem eller faerre."""
    start = date(2026, 10, 2) - timedelta(days=len(kurser) - 1)
    return [Kursrad(dato=start + timedelta(days=i), slutt=k, justert_slutt=k, volum=1000) for i, k in enumerate(kurser)]


class TestEndringIProsent:
    def test_regner_fra_forrige_dag(self):
        assert endring_i_prosent(serie([100.0, 110.0])) == pytest.approx(10.0)

    def test_er_none_naar_det_bare_finnes_en_dag(self):
        assert endring_i_prosent(serie([100.0])) is None

    def test_bruker_justert_kurs_ikke_sluttkurs(self):
        """Utbyttedagen: close faller, justert kurs gjoer det ikke.

        Prosenten skal foelge den justerte serien, ellers ser et ordinaert
        utbytte ut som et kursfall.
        """
        rader = serie([100.0, 100.0], slutt=[106.0, 100.0])
        assert endring_i_prosent(rader) == pytest.approx(0.0)

    def test_justert_stigning_vises_selv_om_slutt_staar_stille(self):
        """Motsatt vei: slutt er lik begge dager, justert kurs stiger 10 %.
        Prosenten skal vaere 10, ikke 0. Slutt ligger over begge de justerte
        kursene, saa baade fra- og til-kursen maa vaere den justerte."""
        rader = serie([100.0, 110.0], slutt=[120.0, 120.0])
        assert endring_i_prosent(rader) == pytest.approx(10.0)


class TestByggRad:
    def test_gir_none_uten_kursrader(self):
        assert bygg_rad(post(EQNR, []), IDAG) is None

    def test_viser_ujustert_sluttkurs(self):
        rad = bygg_rad(post(EQNR, serie([400.0], slutt=[419.0])), IDAG, KORT)
        assert rad.sluttkurs == 419.0

    def test_dato_er_en_date(self):
        """AD-20: datoen er en kalenderdato hele veien. Malen skriver den."""
        rad = bygg_rad(post(EQNR, serie([100.0, 101.0], fra_dato=17)), IDAG, KORT)
        assert rad.dato == date(2026, 9, 18)

    def test_utbyttedag_foelger_justert_kurs_og_viser_slutt(self):
        """Utbyttedagen gjennom hele raden: slutt faller 6 %, justert kurs
        staar stille. Endring og signal foelger den justerte, sluttkursen er
        slutt."""
        justert = [100.0, 100.4, 99.8, 100.2, 99.9, 100.1]
        slutt = [kurs * 1.06 for kurs in justert[:-1]] + [justert[-1]]

        rad = bygg_rad(post(EQNR, serie(justert, slutt=slutt)), IDAG, KORT)

        assert rad.sluttkurs == slutt[-1]
        assert rad.endring_prosent == pytest.approx((100.1 - 99.9) / 99.9 * 100)
        assert rad.styrke == 0

    def test_kort_serie_gir_rad_uten_signal(self):
        """NFR-03: manglende data for en aksje stopper ikke hovedflyten."""
        rad = bygg_rad(post(EQNR, serie([100.0, 101.0])), IDAG, KORT)

        assert rad is not None
        assert rad.vurdering is None
        assert rad.styrke is None
        assert rad.tekst == "signalet kunne ikke regnes"
        assert rad.retning.tekst == "Ukjent"

    def test_lang_nok_serie_gir_signal(self):
        rad = bygg_rad(post(EQNR, serie([100.0] * 5 + [130.0])), IDAG, KORT)

        assert rad.vurdering is not None
        assert rad.tekst is None
        assert rad.styrke in (0, 1, 2, 3)


class TestRetningsvisning:
    def test_alle_fire_retninger_har_visning(self):
        for retning in (POSITIV, NEGATIV, BLANDET, INGEN):
            assert retning in RETNINGSVISNING

    @pytest.mark.parametrize(
        "retning,symbol",
        [(POSITIV, "↑"), (NEGATIV, "↓"), (BLANDET, "↔"), (INGEN, "–")],
    )
    def test_symbolet_foelger_fr_103(self, retning, symbol):
        assert RETNINGSVISNING[retning].symbol == symbol

    @pytest.mark.parametrize("retning", [POSITIV, NEGATIV, BLANDET, INGEN])
    def test_teksten_er_fr_704s_ord_uendret(self, retning):
        """Visningen oversetter ikke. Staar det Positiv i modellen, staar det
        Positiv paa skjermen."""
        assert RETNINGSVISNING[retning].tekst == retning

    def test_ingen_retning_vises_som_opp_eller_ned(self):
        """Opp/Ned inviterer til aa lese pilen som kursbevegelse, og briefen
        slaar fast at signalet ikke er en anbefaling om kjoep eller salg."""
        tekster = {v.tekst for v in RETNINGSVISNING.values()}
        assert "Opp" not in tekster
        assert "Ned" not in tekster

    def test_de_tre_kanalene_er_forskjellige_per_retning(self):
        """Tekst, symbol og klasse skal skille retningene hver for seg.

        Faller to retninger sammen i en av kanalene, er den kanalen ikke
        lenger en av de tre uavhengige i FR-103.
        """
        for felt in ("tekst", "symbol", "klasse"):
            verdier = [getattr(v, felt) for v in RETNINGSVISNING.values()]
            assert len(set(verdier)) == len(verdier), felt


class TestSortering:
    def test_sterkest_signal_foerst(self):
        rolig = serie([100.0] * 6)
        urolig = serie([100.0, 90.0, 110.0, 95.0, 105.0, 140.0], [1, 1, 1, 1, 1, 9999])
        kilde = lager({"EQNR": rolig, "DNB": urolig})

        rader = bygg_oversikt(kilde, IDAG, KORT)

        assert rader[0].styrke >= rader[1].styrke

    def test_absolutt_endring_avgjoer_ved_lik_styrke(self):
        """Absolutt, ikke fortegn: et stort fall skal ikke havne bakerst (FR-102).

        EQNR faller 6 %, DNB stiger 3 %. Begge faar styrke 2, saa det er
        endringen som avgjoer. Uten abs ville stigningen (+3) komme foran
        fallet (-6). Fallet er heller ikke foerst alfabetisk, saa en
        andresortering paa navn ville ogsaa feilet.
        """
        stort_fall = serie([100.0] * 5 + [94.0])
        opp = serie([100.0] * 5 + [103.0])
        kilde = lager({"EQNR": stort_fall, "DNB": opp})

        rader = bygg_oversikt(kilde, IDAG, KORT)
        styrker = {r.aksje.symbol: r.styrke for r in rader}

        assert styrker["EQNR"] == styrker["DNB"] == 2, styrker
        assert [r.aksje.symbol for r in rader] == ["EQNR", "DNB"], (
            "ved lik styrke skal stoerst absolutt endring staa foerst"
        )

    def test_rader_uten_signal_sorteres_sist(self):
        kilde = lager({"EQNR": serie([100.0, 101.0]), "DNB": serie([100.0] * 5 + [130.0])})

        rader = bygg_oversikt(kilde, IDAG, KORT)

        assert rader[-1].aksje.symbol == "EQNR"
        assert rader[-1].styrke is None

    def test_rad_uten_vurdering_staar_bak_styrke_0(self):
        """Story 2.2b, FR-102: en rad uten vurdering sorteres sist, ogsaa bak
        styrke 0 med mindre endring. Ville feilet hvis raden uten vurdering
        ble sortert som styrke 0 (M11): da avgjoer endringen, og den er
        stoerst for EQNR."""
        uten = post(EQNR, serie([100.0] * 5 + [130.0]), innhold=None)
        null = post(DNB, serie([100.0] * 6))
        assert null.innhold.styrke == 0

        rader = bygg_oversikt([uten, null], IDAG, KORT)

        assert [r.aksje.symbol for r in rader] == ["DNB", "EQNR"]


class TestByggOversikt:
    def test_aksjer_uten_data_faller_ut_men_resten_staar(self):
        kilde = [post(EQNR, []), post(DNB, serie([100.0] * 6))]

        rader = bygg_oversikt(kilde, IDAG, KORT)

        assert [r.aksje.symbol for r in rader] == ["DNB"]
        # Aksjene, så siden kan lenke navnet til aksjesiden (gruppens svar
        # 23.10 kl. 09:24, b).
        assert [aksje.navn for aksje in uten_kurser(kilde)] == ["Equinor"]

    def test_tom_kilde_gir_tom_oversikt_uten_aa_kaste(self):
        assert bygg_oversikt([], IDAG, KORT) == []

    def test_hver_rad_har_de_fem_kolonnene_fr_101_krever(self):
        kilde = lager({"EQNR": serie([100.0] * 6)})
        rad = bygg_oversikt(kilde, IDAG, KORT)[0]

        assert rad.aksje.navn
        assert isinstance(rad.sluttkurs, float)
        assert rad.endring_prosent is not None
        assert rad.styrke is not None
        assert rad.retning.tekst


def lager_med_tider(tider: dict[str, datetime]) -> list[Oversiktspost]:
    """Poster der hvert symbol er hentet paa sin egen tid, slik AD-15 gir
    det naar ett symbol feiler og beholder sin gamle serie."""
    return [post(AKSJER[symbol], serie([100.0] * 6), hentet=tid) for symbol, tid in tider.items()]


ELDRE = datetime(2026, 9, 20, 15, 40, tzinfo=timezone.utc)


class TestSistHentet:
    """Story 1.4c, FR-101: hvor gamle dataene er, per symbol."""

    def test_raden_faar_symbolets_egen_tid(self):
        kilde = lager_med_tider({"EQNR": ELDRE, "DNB": HENTET})

        rader = {r.aksje.symbol: r for r in bygg_oversikt(kilde, IDAG, KORT)}

        assert rader["EQNR"].sist_hentet == ELDRE
        assert rader["DNB"].sist_hentet == HENTET

    def test_sidens_tidsstempel_er_det_eldste(self):
        """Det nyeste ville faatt en side med en fersk rad og fjorten
        foreldede til aa se fersk ut."""
        kilde = lager_med_tider({"EQNR": HENTET, "DNB": ELDRE})

        assert sidens_tidsstempel(bygg_oversikt(kilde, IDAG, KORT)) == ELDRE

    def test_alle_like_ferske_gir_den_felles_tiden_og_ingen_egne(self):
        rader = bygg_oversikt(lager_med_tider({"EQNR": HENTET, "DNB": HENTET}), IDAG, KORT)

        assert sidens_tidsstempel(rader) == HENTET
        assert eldre_enn_nyeste(rader) == set()

    def test_bare_den_eldste_raden_viser_sin_egen_tid(self):
        rader = bygg_oversikt(lager_med_tider({"EQNR": ELDRE, "DNB": HENTET}), IDAG, KORT)

        assert eldre_enn_nyeste(rader) == {"EQNR"}

    def test_uten_rader_er_det_ingen_tid(self):
        assert sidens_tidsstempel([]) is None
        assert eldre_enn_nyeste([]) == set()


class TestNorskTid:
    """AD-20: UTC i modellen, Europe/Oslo foerst i visningen."""

    def test_formatet(self):
        tid = datetime(2026, 9, 24, 18, 5, tzinfo=timezone.utc)
        assert norsk_tid(tid, 2026) == "24.09 kl. 20.05"

    def test_sommertid_over_midnatt(self):
        """22.30 UTC er 00.30 neste dag i Oslo om sommeren. Datoen skifter."""
        tid = datetime(2026, 9, 24, 22, 30, tzinfo=timezone.utc)
        assert norsk_tid(tid, 2026) == "25.09 kl. 00.30"

    def test_vintertid(self):
        """Etter 25.10 er Oslo en time foran UTC, ikke to. En fast +2 timer
        ville gitt 17.11 kl. 00.30 her."""
        tid = datetime(2026, 11, 16, 22, 30, tzinfo=timezone.utc)
        assert norsk_tid(tid, 2026) == "16.11 kl. 23.30"


class TestSidensDato:
    """Story 8.0: datoen over tabellen er den eldste blant radene som vises,
    samme prinsipp som sidens tidsstempel (FR-101), og avhenger ikke av
    sorteringen."""

    def _rader(self):
        # EQNR har sterkere signal og sorteres foerst, men DNB har eldre dato.
        kilde = lager(
            {
                "EQNR": serie([100.0] * 5 + [104.0], fra_dato=3),
                "DNB": serie([100.0] * 6, fra_dato=1),
            }
        )
        return bygg_oversikt(kilde, IDAG, KORT)

    def test_radene_i_to_rekkefoelger_gir_samme_dato(self):
        rader = self._rader()
        assert sidens_dato(rader) == sidens_dato(list(reversed(rader)))

    def test_eldre_rad_gir_den_eldre_datoen(self):
        rader = self._rader()
        assert [rad.aksje.symbol for rad in rader] == ["EQNR", "DNB"]
        assert sidens_dato(rader) == date(2026, 9, 6)

    def test_uten_rader_er_none(self):
        assert sidens_dato([]) is None


class TestTilstandene:
    """Story 2.2b, FR-409: siden viser raden i vurdering gjennom tilstand(),
    og regner aldri signalet."""

    def test_styrke_0_er_et_svar_ikke_en_mangel(self):
        """Ville feilet hvis styrke 0 ble vist som «–» (M6)."""
        rad = bygg_rad(post(EQNR, serie([100.0] * 6)), IDAG, KORT)
        assert rad.styrke == 0
        assert rad.tekst is None
        assert rad.retning.tekst == INGEN

    @pytest.mark.parametrize("grunn", list(Grunn))
    def test_rad_med_grunn_viser_grunnen_ikke_styrke_0(self, grunn):
        """Ville feilet hvis en rad med grunn ble vist som styrke 0 (M5)."""
        rad = bygg_rad(post(EQNR, serie([100.0] * 6), innhold=grunn), IDAG, KORT)
        assert rad.tilstand.art is Art.GRUNN
        assert rad.styrke is None
        assert rad.tekst == GRUNNTEKST[grunn]
        assert rad.retning.tekst == "Ukjent"

    def test_tekstene_for_grunnene(self):
        assert GRUNNTEKST == {
            Grunn.SYMBOL_FEILET: "hentingen feilet",
            Grunn.KURS_IKKE_FRA_DAGEN: "ingen kurs fra dagen",
            Grunn.SIGNAL_IKKE_REGNET: "signalet kunne ikke regnes",
        }

    def test_ingen_rad_paa_en_boersdag_er_ikke_vurdert(self):
        """Kurser uten rad, som etter --les-inn. Ville feilet hvis siden
        regnet signalet naar raden mangler (M1): serien er lang nok til aa
        gi et signal med de korte vinduene."""
        rader = boersdager([100.0, 100.0, 100.0, 100.0, 130.0])  # 28.09 til 02.10
        rad = bygg_rad(post(EQNR, rader, innhold=None), IDAG, KORT)
        assert rad.tilstand.art is Art.IKKE_KJOERT
        assert rad.tekst == IKKE_VURDERT
        assert rad.ikke_vurdert
        assert rad.styrke is None

    def test_ingen_rad_paa_en_dag_som_ikke_er_boersdag(self):
        rader = serie([100.0, 101.0], fra_dato=5)  # 05.09 og 06.09, helg
        rad = bygg_rad(post(EQNR, rader, innhold=None), IDAG, KORT)
        assert rad.tilstand.art is Art.IKKE_BOERSDAG
        assert rad.tekst == IKKE_BOERSDAG

    def test_utenfor_boerskalenderen_gir_tekst_ikke_feil(self):
        """Ville feilet hvis UtenforKalenderen ikke ble fanget (M9). Story
        2.16, spørsmål 2 (U100): teksten sier året kalenderen begynner i, lest
        fra boersdag.py. Ville feilet hvis året var borte."""
        rader = [Kursrad(dato=date(2025, 3, 3), slutt=100.0, justert_slutt=100.0, volum=1)]
        rad = bygg_rad(post(EQNR, rader, innhold=None), date(2025, 3, 4), KORT)
        assert rad.tilstand is None
        assert rad.tekst == "utenfor børskalenderen, som begynner i 2026"

    def test_utenfor_boerskalenderen_foelger_foerste_aar(self, monkeypatch):
        """Gjennomgangen av 2.16 (VG1): året leses fra boersdag.py når teksten
        brukes. Ville feilet hvis det var skrevet fast eller lest ved import."""
        monkeypatch.setattr(boersdag, "FOERSTE_AAR", 2027)
        rader = [Kursrad(dato=date(2026, 3, 2), slutt=100.0, justert_slutt=100.0, volum=1)]
        rad = bygg_rad(post(EQNR, rader, innhold=None), date(2026, 3, 3), KORT)
        assert rad.tekst == "utenfor børskalenderen, som begynner i 2027"

    def test_dato_etter_i_dag_gir_tekst_ikke_feil(self):
        rader = serie([100.0, 101.0], fra_dato=17)
        rad = bygg_rad(post(EQNR, rader), date(2026, 9, 1), KORT)
        assert rad.tilstand is None
        assert rad.tekst == ETTER_I_DAG
        assert rad.styrke is None

    def test_vurderingen_fra_raden_ikke_fra_serien(self):
        """Raden avgjoer, ogsaa naar serien ville gitt noe annet. Her en rad
        med styrke 3 paa en flat serie, som ville gitt styrke 0."""
        lagret = Vurdering(
            styrke=3,
            retning=NEGATIV,
            trend=-1,
            bevegelse=-1,
            interesse=-1,
            slutt=100.0,
            justert_slutt=100.0,
            trend_avvik=-0.05,
            dagens_endring=-0.04,
            standardavvik=0.01,
            volumforhold=0.2,
        )
        rad = bygg_rad(post(EQNR, serie([100.0] * 6), innhold=lagret), IDAG, KORT)
        assert rad.styrke == 3
        assert rad.retning.tekst == NEGATIV
        assert rad.skiller_seg_ut

    def test_markedsoversikten_regner_ikke_signalet(self):
        """Story 2.2b: en vei til tallet. Ville feilet hvis beregn_signal
        eller vurder ble tatt inn igjen (M1)."""
        import markedsoversikt

        assert not hasattr(markedsoversikt, "beregn_signal")
        assert not hasattr(markedsoversikt, "vurder")


def test_norsk_tid_med_aar_naar_aaret_er_et_annet():
    """Story 8.0c: aaret i norsk tid vises naar det er et annet enn i_aar."""
    tid = datetime(2025, 9, 24, 18, 5, tzinfo=timezone.utc)
    assert norsk_tid(tid, 2026) == "24.09.2025 kl. 20.05"
    assert norsk_tid(tid, 2025) == "24.09 kl. 20.05"


def test_norsk_tid_rundt_nyttaar():
    """ECH5: 31.12 kl. 23.30 UTC er 01.01 i Oslo, og aaret sammenlignes med
    aaret i Oslo."""
    tid = datetime(2026, 12, 31, 23, 30, tzinfo=timezone.utc)
    assert norsk_tid(tid, 2027) == "01.01 kl. 00.30"
    assert norsk_tid(tid, 2026) == "01.01.2027 kl. 00.30"


def _lagret(trend: int, bevegelse: int, interesse: int) -> Vurdering:
    """En vurdering med de tre fortegnene, slik den kunne staatt i basen."""
    utslag = [v for v in (trend, bevegelse, interesse) if v]
    if not utslag:
        retning = INGEN
    elif all(v > 0 for v in utslag):
        retning = POSITIV
    elif all(v < 0 for v in utslag):
        retning = NEGATIV
    else:
        retning = BLANDET
    return Vurdering(
        styrke=len(utslag),
        retning=retning,
        trend=trend,
        bevegelse=bevegelse,
        interesse=interesse,
        slutt=100.0,
        justert_slutt=100.0,
        trend_avvik=0.0,
        dagens_endring=0.0,
        standardavvik=0.01,
        volumforhold=1.0,
    )


class TestStory80e:
    """T, B og I og de to delene i oversikten, uten HTML."""

    def test_sjekkene_leses_fra_den_lagrede_vurderingen(self):
        """En flat serie ville gitt 0 paa alle tre. Vurderingen sier noe
        annet, og raden viser den. Ville feilet hvis T, B og I ble regnet av
        kursene."""
        rader = serie([100.0] * 6)
        rad = bygg_rad(post(EQNR, rader, innhold=_lagret(1, -1, 0)), IDAG, KORT)
        assert rad.sjekker == (("T", "trend", "+1"), ("B", "bevegelse", "-1"), ("I", "interesse", "0"))

    @pytest.mark.parametrize("innhold", [None, Grunn.SYMBOL_FEILET])
    def test_ingen_sjekker_uten_vurdering(self, innhold):
        rad = bygg_rad(post(EQNR, serie([100.0] * 6), innhold=innhold), IDAG, KORT)
        assert rad.vurdering is None
        assert rad.sjekker == ()

    def test_delingen_bruker_terskelen_og_beholder_rekkefoelgen(self):
        """Styrke paa terskelen skiller seg ut (FR-705). Ville feilet med >
        i stedet for >=, eller med terskelen skrevet fast."""
        from markedsoversikt import del_i_to

        poster = [
            post(EQNR, serie([100.0] * 6), innhold=_lagret(1, 1, 0)),  # 2
            post(DNB, serie([100.0] * 6), innhold=_lagret(1, 0, 0)),  # 1
        ]
        ut, oevrige = del_i_to(bygg_oversikt(poster, IDAG, KORT))
        assert [r.aksje.symbol for r in ut] == ["EQNR"]
        assert [r.aksje.symbol for r in oevrige] == ["DNB"]
        hoey = Parametre(ma_vindu=5, volatilitet_vindu=3, volum_vindu=3, terskel=3)
        ut, oevrige = del_i_to(bygg_oversikt(poster, IDAG, hoey))
        assert ut == [] and [r.aksje.symbol for r in oevrige] == ["EQNR", "DNB"]


def _rad(navn: str, kurs: float, endring: float | None, vurdering: Vurdering | None):
    """En rad med akkurat de verdiene testen trenger - story 8.15."""
    from markedsoversikt import Rad
    from tilstand import Tilstand

    aksje = Aksje(navn.upper(), f"{navn.upper()}.OL", navn, "Energi")
    return Rad(
        aksje=aksje,
        dato=IDAG,
        sluttkurs=kurs,
        endring_prosent=endring,
        tilstand=Tilstand(Art.SVAR, vurdering) if vurdering else None,
        tekst=None if vurdering else IKKE_VURDERT,
    )


# Story 8.15. FR-102 gir E, A, B, F, C, D. Endringen i kroner (kurs ×
# prosent) og i absoluttverdi gir en annen rekkefølge enn prosent med
# fortegn. D og F har lik kurs og lik endring, så FR-102 avgjør mellom dem.
_RADENE = {
    "A": _rad("Alfa", 400.0, -2.0, _lagret(1, 1, 0)),  # 2 Positiv
    "B": _rad("Beta", 200.0, 3.5, _lagret(-1, 0, 0)),  # 1 Negativ
    "C": _rad("Ceta", 120.0, None, _lagret(0, 0, 0)),  # 0 Ingen, én kursdag
    "D": _rad("Delta", 80.0, 1.0, None),  # ikke vurdert, Ukjent
    "E": _rad("Eps", 10.0, -3.0, _lagret(1, -1, 0)),  # 2 Blandet
    "F": _rad("Fi", 80.0, 1.0, _lagret(0, -1, 0)),  # 1 Negativ
}


class TestSorteringVedKlikk:
    """Story 8.15: sortering ved klikk, svar 1 og 2 på planen kl. 13:44."""

    @staticmethod
    def _sortert(kolonne, orden):
        from markedsoversikt import Sortering, sorter

        # Rekkefølgen inn er ikke FR-102, så testen ser at sorter selv
        # bruker FR-102 ved lik verdi.
        inn = [_RADENE[n] for n in "DCFBAE"]
        sortering = Sortering.fra_adressen(kolonne, orden)
        return "".join(n for rad in sorter(inn, sortering) for n, r in _RADENE.items() if r is rad)

    @pytest.mark.parametrize(
        "kolonne, orden, forventet",
        [
            ("kurs", "synkende", "ABCFDE"),
            ("kurs", "stigende", "EFDCBA"),
            ("endring", "synkende", "BFDAEC"),
            ("endring", "stigende", "EAFDBC"),
            ("signal", "synkende", "EABFCD"),
            ("signal", "stigende", "CBFEAD"),
            # Story 8.37c (gruppen 07.12 kl. 10:20): Positiv, Blandet, Negativ,
            # Ingen, og Ukjent sist i begge retninger.
            ("retning", "stigende", "AEBFCD"),
            ("retning", "synkende", "CBFEAD"),
        ],
    )
    def test_kolonnen_og_retningen(self, kolonne, orden, forventet):
        """Svar 1 og 2. Ville feilet med endringen i kroner eller i
        absoluttverdi, uten FR-102 ved lik verdi, med en rad uten verdi
        først når rekkefølgen snus, eller med Positiv først."""
        assert self._sortert(kolonne, orden) == forventet

    def test_rader_uten_verdi_staar_sist_i_begge_retninger(self):
        """«Ville feilet hvis» i storyen: en rad uten signal først når
        rekkefølgen snus."""
        for orden in ("synkende", "stigende"):
            assert self._sortert("signal", orden)[-1] == "D", orden
            assert self._sortert("endring", orden)[-1] == "C", orden
            assert self._sortert("retning", orden)[-1] == "D", orden

    def test_uten_valg_er_rekkefoelgen_uendret(self):
        from markedsoversikt import sorter

        inn = [_RADENE[n] for n in "EABFCD"]
        assert sorter(inn, None) == inn
        assert sorter(inn, None) is not inn

    @pytest.mark.parametrize(
        "kolonne, orden",
        [
            (None, None),
            ("endring", None),
            (None, "synkende"),
            ("navn", "synkende"),
            ("endring", "opp"),
            ("ENDRING", "synkende"),
            ("", ""),
        ],
    )
    def test_ukjent_i_adressen_gir_ingen_sortering(self, kolonne, orden):
        from markedsoversikt import Sortering

        assert Sortering.fra_adressen(kolonne, orden) is None

    def test_foerste_klikk_og_neste_klikk(self):
        """Svar 1: synkende først, svar 2: A til Å først for Retning, og et
        nytt klikk på samme kolonne snur."""
        from markedsoversikt import Sortering, neste_orden

        for kolonne in ("kurs", "endring", "signal"):
            assert neste_orden(kolonne, None) == "synkende"
            assert neste_orden(kolonne, Sortering(kolonne, "synkende")) == "stigende"
            assert neste_orden(kolonne, Sortering(kolonne, "stigende")) == "synkende"
            assert neste_orden(kolonne, Sortering("retning", "stigende")) == "synkende"
        assert neste_orden("retning", None) == "stigende"
        assert neste_orden("retning", Sortering("retning", "stigende")) == "synkende"

    def test_retningene_i_rekkefoelgen_gruppen_valgte(self):
        """Story 8.37c (del 2, steg 8; gruppen 07.12 kl. 10:20): Positiv,
        Blandet, Negativ, Ingen. Var alfabetisk (8.15, svar 2)."""
        from markedsoversikt import RETNINGSGRUPPER

        assert RETNINGSGRUPPER == (POSITIV, BLANDET, NEGATIV, INGEN)
        vist = [RETNINGSVISNING[r].tekst for r in RETNINGSGRUPPER]
        assert vist == ["Positiv", "Blandet", "Negativ", "Ingen"]

    def test_sortering_laget_direkte_maa_vaere_kjent(self):
        """Gjennomgangen (BH9)."""
        from markedsoversikt import Sortering

        with pytest.raises(ValueError):
            Sortering("navn", "synkende")
        with pytest.raises(ValueError):
            Sortering("endring", "opp")

    def test_navnet_ved_lik_verdi_i_norsk_alfabet(self):
        """Gjennomgangen (ECH4): Æ, Ø og Å etter Z, og små som store."""
        from markedsoversikt import Sortering, sorter

        lik = _lagret(1, 1, 0)
        rader = [_rad(navn, 100.0, 1.0, lik) for navn in ("Åsen", "Ørje", "zeta", "Ærø", "Alfa")]
        sortert = sorter(rader, Sortering("kurs", "synkende"))
        assert [r.aksje.navn for r in sortert] == ["Alfa", "zeta", "Ærø", "Ørje", "Åsen"]


def test_oppdatert_med_ukedagen_i_norsk_tid():
    """Story 8.0d (VG1 i gjennomgangen): kl. 22.30 UTC torsdag 24.09 er
    fredag 25.09 kl. 00.30 i Norge, og ukedagen følger datoen."""
    from markedsoversikt import oppdatert

    tid = datetime(2026, 9, 24, 22, 30, tzinfo=timezone.utc)
    assert oppdatert(tid, 2026) == "fredag 25.09 kl. 00.30"
    assert oppdatert(datetime(2025, 11, 16, 22, 30, tzinfo=timezone.utc), 2026) == "søndag 16.11.2025 kl. 23.30"


class TestSelskapSorteres:
    """Story 8.15b (gruppens svar 18.10 kl. 22:06): Selskap sorteres A til Å
    først, i norsk rekkefølge."""

    @staticmethod
    def _navnene(orden):
        from markedsoversikt import Sortering, sorter

        inn = [_rad(n, 100.0, 1.0, None) for n in ("Ålesund", "zeta", "Ørsta", "æble", "Bergen", "aker")]
        return [rad.aksje.navn for rad in sorter(inn, Sortering("selskap", orden))]

    def test_a_til_aa_i_norsk_rekkefoelge(self):
        """Æ, Ø og Å etter Z, og uten forskjell på store og små bokstaver.
        Ville feilet med navnet sortert på kodepunkt: da står store bokstaver
        foer smaa, og Å foer Æ og Ø."""
        assert self._navnene("stigende") == ["aker", "Bergen", "zeta", "æble", "Ørsta", "Ålesund"]

    def test_et_nytt_klikk_snur(self):
        """Ville feilet hvis synkende ga samme rekkefølge som stigende."""
        assert self._navnene("synkende") == ["Ålesund", "Ørsta", "æble", "zeta", "Bergen", "aker"]

    def test_foerste_klikk_er_a_til_aa(self):
        """Ville feilet hvis Selskap begynte med Å til A, som tallkolonnene."""
        from markedsoversikt import neste_orden

        assert neste_orden("selskap", None) == "stigende"

    def test_navnet_ikke_tickeren(self):
        """Gjennomgangen av 8.15b (BH2): ticker og navn gir ulik rekkefølge
        her. Ville feilet hvis Selskap ble sortert på tickeren."""
        from markedsoversikt import Rad, Sortering, sorter

        def rad(symbol, navn):
            return Rad(
                aksje=Aksje(symbol, f"{symbol}.OL", navn, "Energi"),
                dato=IDAG,
                sluttkurs=100.0,
                endring_prosent=1.0,
                tilstand=None,
                tekst=IKKE_VURDERT,
            )

        inn = [rad("AAA", "Beta"), rad("ZZZ", "Alfa")]
        assert [r.aksje.navn for r in sorter(inn, Sortering("selskap", "stigende"))] == ["Alfa", "Beta"]
