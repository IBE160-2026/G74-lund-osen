"""KI-teksten i aksjedetaljen - story 10.3, FR-601, FR-602, NFR-04, NFR-05,
NFR-06.

Ren logikk: av raden i KILogg og vurderingen som vises, regnes det som skal
staa paa siden. Regelforklaringen (FR-706) staar alltid foerst, og
KI-teksten under den, merket som laget av KI, med modellnavnet og
tjenesten (FR-602). En dag uten KI-tekst sier det, og hvorfor, i stedet for
aa vise et tomt felt.

KI-teksten vises bare naar grunnlaget i raden stemmer med vurderingen som
vises: samme styrke, samme retning og samme fortegn for de tre sjekkene
(FR-602). Er vurderingen skrevet paa nytt samme dag, vises dagen uten
KI-tekst (svar 3 kl. 15:53).

En vakt paa vaar side (NFR-06): en tekst med «kjøp», «selg» eller «anbefal»
vises ikke, selv om den besto kontrollen i FR-603. Den staar i loggen.

Webserveren skriver aldri i loggen og kaller aldri en modell (AD-10), saa
denne fila importerer verken ki_modell eller ki_lokal.

Bryteren (FR-601, svar 4) er en informasjonskapsel. 8.10b flytter den til
innstillingene og bruker samme kapsel.
"""

import re
import unicodedata
from collections.abc import Mapping
from dataclasses import dataclass

from markupsafe import Markup, escape

from dagsgrunnlag import for_promptversjon
from kilogg import SKREVET_FOR_HAAND, KIRad, Reservetekst
from vurderingsdata import Vurdering

KAPSEL = "ose_ki"
PAA = "paa"
AV = "av"

# NFR-06: ordene vakten stopper, uansett boeyning og ogsaa inni et
# sammensatt ord («salgsanbefaling», «aksjekjøp»). Vakten er grov: den
# stopper ogsaa en beskrivelse som «mange kjøpere», og da er dagen uten
# KI-tekst, ikke feil (gjennomgangen av 10.3, BH3, ECH, VG4).
_VAKT = re.compile(r"(kjøp|kjop|selg|solg|salg|anbefal|tilr[åa]d)", re.IGNORECASE)
_USYNLIGE = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff"))

VIST = "vist"
INGEN_RAD = "ingen_rad"
# Svar kl. 23:57: andre aksjer har rader for dagen, men ikke denne.
INGEN_FOR_AKSJEN = "ingen_for_aksjen"
# Loggen kunne ikke leses, eller det er ingen vurdering aa forklare. Da vet
# siden ikke hvorfor, og sier ingen grunn (gjennomgangen av PR 2, BH3, ECH, VG3).
UKJENT = "ukjent"
MODELLEN_FEILET = "modellen_feilet"
# Story 8.49 (gruppens svar 14.12 kl. 02:25, steg 1): «svarte ikke» og «ga ingen
# tekst» er én tekst (MODELLEN_FEILET). En KI-tjeneste som avviste noekkelen
# eller sa at kvoten er brukt opp, har egne tekster, bare naar grunnen i raden
# viser det (tjenestens_grunn).
NOEKKELEN_AVVIST = "noekkelen_avvist"
KVOTEN_BRUKT_OPP = "kvoten_brukt_opp"
BESTO_IKKE = "besto_ikke"
STEMMER_IKKE = "stemmer_ikke"
STOPPET_AV_VAKTEN = "stoppet_av_vakten"
# Story 8.2b, b (U6): demoen har KI-tekst bare for siste boersdag, saa grunnen
# i INGEN_RAD stemmer ikke der.
INGEN_I_DEMOEN = "ingen_i_demoen"
# Story 3.7 (tillegg 1, spoersmaal 8 i spesifikasjonen): i den ekte versjonen
# er en dag uten rad i KI-loggen en dag uten modell, slik siden kan se det
# uten ny migrasjon. En tekst kontrollen stoppet, har en rad. Siden lenker
# til installasjonen, og demoen er som foer.
INGEN_MODELL = "ingen_modell"
# Story 9.34 (gruppens svar 09.12 kl. 21:08, steg 2; README-proeven 07.12):
# startskriptet har merket at modellen er hentet eller en egen noekkel er
# lagret (MODELL_KLAR_FIL), men teksten er ikke laget ennaa. Da lenker siden
# ikke til installasjonen.
MODELLEN_ER_KLAR = "modellen_er_klar"
# Gruppens svar 10.12 kl. 11:40 (T1 i gjennomgangen av 9.34): merket finnes,
# men siste dag er ikke inneværende børsdag, så den dagen kan ikke få tekst
# (AD-7). Teksten kommer fra neste henting etter kl. 22.
MODELLEN_ER_KLAR_SENERE = "modellen_er_klar_senere"
# Fila startskriptet skriver i data/, ved siden av db/ (start/ki-modell.ps1).
MODELL_KLAR_FIL = "ki-modell-klar"

# Story 8.49 (gruppens svar 14.12 kl. 01:50, steg 1, og kl. 02:05, steg 2): en
# dag som har en rad i KI-loggen, faar aldri en ny tekst, fordi raden staar
# (FR-604, AD-7, triggerne i 0005_ki_logg.sql), heller ikke ved en ny henting
# samme kveld. Tekstene sier derfor «for denne dagen», og at neste boersdag
# faar KI-tekst. UTEN_INGEN_TEKST, UTEN_NOEKKELEN og UTEN_KVOTEN er gruppens
# ordlyd kl. 02:25; de andre er i samme form (kl. 02:05). Ingen tall, ingen
# noekkel og ikke grunnen fra raden (regel 16 og 21): den staar i loggen.
NESTE_BOERSDAG = "Neste børsdag får KI-tekst som vanlig."
UTEN_INGEN_TEKST = f"KI-teksten kunne ikke lages for denne dagen: språkmodellen ga ingen tekst. {NESTE_BOERSDAG}"
UTEN_NOEKKELEN = "KI-teksten kunne ikke lages for denne dagen: KI-tjenesten avviste nøkkelen. Sjekk nøkkelen i .env."
UTEN_KVOTEN = "KI-teksten kunne ikke lages for denne dagen: kvoten hos KI-tjenesten er brukt opp."
UTEN_KONTROLLEN = f"KI-teksten for denne dagen ble stoppet av kontrollen og vises ikke. {NESTE_BOERSDAG}"
UTEN_VAKTEN = f"KI-teksten for denne dagen vises ikke: den kunne leses som et råd. {NESTE_BOERSDAG}"
UTEN_STEMMER_IKKE = (
    "KI-teksten for denne dagen vises ikke: vurderingen er skrevet på nytt etter at teksten ble laget. "
    f"{NESTE_BOERSDAG}"
)
# Bare «Børsdagen kort fortalt»: grunnlaget i raden er ikke det siden regner.
DAGEN_STEMMER_IKKE = (
    f"KI-teksten for denne dagen vises ikke: det modellen fikk, er ikke det samme som siden viser nå. {NESTE_BOERSDAG}"
)

# Story 8.49 (gruppens svar 14.12 kl. 02:25, steg 1): ki_sky.kall skriver
# «<tjeneste> svarte HTTP <kode>», og raden faar «modellen feilet: » foran. 401
# og 403 er en avvist noekkel, 429 en brukt opp kvote. Ollama har ingen noekkel
# og ingen kvote, saa en kode fra Ollama er MODELLEN_FEILET. Siden leser bare
# teksten i raden og importerer ikke adapterne (AD-10);
# tests/test_ki_grunnen_8_49.py lager grunnene med ki_sky.kall.
_TJENESTEN_SVARTE = re.compile(r"modellen feilet: (?!Ollama )\S+ svarte HTTP (\d+)$")
_KODENE = {"401": NOEKKELEN_AVVIST, "403": NOEKKELEN_AVVIST, "429": KVOTEN_BRUKT_OPP}


def tjenestens_grunn(grunn: str | None) -> str:
    """Tilstanden for en rad uten tekst: NOEKKELEN_AVVIST eller
    KVOTEN_BRUKT_OPP naar grunnen viser det, ellers MODELLEN_FEILET, som sier
    det minste (svaret 30.11 kl. 20:34-20:40 i 10.15)."""
    m = _TJENESTEN_SVARTE.match(grunn) if isinstance(grunn, str) else None
    return _KODENE.get(m.group(1), MODELLEN_FEILET) if m else MODELLEN_FEILET


GRUNNER = {
    # Svar kl. 23:57 15.10: siden sier hvorfor med det loggen kan vise. Den
    # noeyaktige grunnen staar i utskriften fra hentingen (FR-601).
    INGEN_RAD: "Ingen KI-tekst for denne dagen: KI var slått av, eller modellen svarte ikke da hentingen gikk.",
    INGEN_FOR_AKSJEN: "Ingen KI-tekst for denne aksjen: teksten ble ikke laget i hentingen.",
    UKJENT: "Ingen KI-tekst for denne dagen.",
    # Story 10.15 (G11 i kodegjennomgangen av v1, gruppens svar 30.11
    # kl. 20:34-20:40): foer «modellen svarte ikke». En rad uten tekst kan
    # ogsaa vaere et tomt svar eller et avslag, og da svarte modellen.
    # Story 8.49 (svaret 14.12 kl. 02:25): én tekst for begge, og egne tekster
    # for en avvist noekkel og en brukt opp kvote (tjenestens_grunn).
    MODELLEN_FEILET: UTEN_INGEN_TEKST,
    NOEKKELEN_AVVIST: UTEN_NOEKKELEN,
    KVOTEN_BRUKT_OPP: UTEN_KVOTEN,
    BESTO_IKKE: UTEN_KONTROLLEN,
    STEMMER_IKKE: UTEN_STEMMER_IKKE,
    STOPPET_AV_VAKTEN: UTEN_VAKTEN,
    INGEN_I_DEMOEN: "Ingen KI-tekst for denne dagen: demoen har KI-tekst bare for siste børsdag.",
    INGEN_MODELL: "Ingen KI-tekst for denne dagen. Den lages når kursene hentes, på en maskin med en språkmodell.",
    MODELLEN_ER_KLAR: "Ingen KI-tekst for denne dagen ennå. Språkmodellen er klar, og teksten kommer ved neste henting.",
    MODELLEN_ER_KLAR_SENERE: (
        "Ingen KI-tekst for denne dagen. Språkmodellen er klar. "
        "KI-teksten lages fra neste henting etter kl. 22, ikke for denne dagen."
    ),
}


# Story 8.35 (gruppens svar 07.12 kl. 08:45): merket på en eksempeltekst som
# er skrevet for hånd (kilogg.SKREVET_FOR_HAAND). Den står der «Laget av KI»
# ellers står, på aksjesiden og ved «Børsdagen kort fortalt», og da skrives
# ingen linje med modellen.
MERKE_FOR_HAAND = "Eksempeltekst skrevet for hånd i de faste setningsformene, ikke laget av KI."

# Story 4.4 (gruppens svar 18.12 kl. 22:47, b): merket rett under
# reserveteksten, som hentingen laget etter faste regler da kontrollen
# stoppet KI-teksten. Samme moenster som MERKE_FOR_HAAND: ingen «Laget av KI»
# og ingen linje med modellen.
MERKE_RESERVE = "Teksten er laget av appen etter faste regler, fordi KI-teksten for denne dagen ikke besto kontrollen."


@dataclass(frozen=True)
class KIVisning:
    tilstand: str
    tekst: str | None = None
    modell: str | None = None
    # Story 8.35: teksten er skrevet for hånd, ikke av en modell.
    for_haand: bool = False
    # Story 4.4: teksten er reserveteksten, laget av appen etter faste regler.
    reserve: bool = False

    @property
    def vist(self) -> bool:
        return self.tilstand == VIST

    @property
    def grunn(self) -> str | None:
        return GRUNNER.get(self.tilstand)


def stemmer(grunnlag: Mapping[str, object], vurdering: Vurdering) -> bool:
    """FR-602: samme styrke, samme retning og samme fortegn for de tre.
    Verdiene for de tre er fortegnene selv (-1, 0 eller 1), saa de
    sammenlignes som de er."""
    return all(
        grunnlag.get(navn) == getattr(vurdering, navn)
        for navn in ("trend", "bevegelse", "interesse", "styrke", "retning")
    )


def _reserven(rad: KIRad, reserve: Reservetekst | None) -> str | None:
    """Story 4.4: reserveteksten naar den besto og gjelder samme emne som en
    KI-tekst kontrollen stoppet, ellers None."""
    if rad.besto or rad.modellen_feilet or not isinstance(reserve, Reservetekst):
        return None
    return reserve.tekst if reserve.besto and reserve.emne == rad.emne else None


def bygg_ki_visning(
    rad: KIRad | None, vurdering: object, *, andre_har_rader: bool, reserve: Reservetekst | None = None
) -> KIVisning:
    """Det siden viser under regelforklaringen. andre_har_rader sier om andre
    aksjer har rader i KI-loggen for dagen (svar kl. 23:57). Hver kaller maa
    si det (gjennomgangen av PR 2, BH6).

    Story 4.4: stoppet kontrollen KI-teksten, vises reserveteksten naar den
    besto, med de samme vilkaarene som en KI-tekst: grunnlaget stemmer med
    vurderingen, og vakta stopper den ikke. Ellers sier siden at kontrollen
    stoppet teksten, som foer."""
    if rad is None:
        return KIVisning(INGEN_FOR_AKSJEN if andre_har_rader else INGEN_RAD)
    if rad.modellen_feilet:
        return KIVisning(tjenestens_grunn(rad.grunn))
    reservetekst = _reserven(rad, reserve)
    if not rad.besto and reservetekst is None:
        return KIVisning(BESTO_IKKE)
    if not isinstance(vurdering, Vurdering):
        # Ingen vurdering aa forklare. Siden viser da ingen KI-del, men skulle
        # den, sier den ingen grunn (gjennomgangen, BH5, og av PR 2, ECH).
        return KIVisning(UKJENT)
    if not stemmer(rad.grunnlag, vurdering):
        return KIVisning(STEMMER_IKKE)
    vist = reservetekst if reservetekst is not None else rad.tekst
    tekst = unicodedata.normalize("NFC", vist).translate(_USYNLIGE)
    if _VAKT.search(tekst):
        return KIVisning(BESTO_IKKE if reservetekst is not None else STOPPET_AV_VAKTEN)
    if reservetekst is not None:
        return KIVisning(VIST, tekst=reservetekst, reserve=True)
    return KIVisning(VIST, tekst=rad.tekst, modell=_modellnavnet(rad), for_haand=rad.modell == SKREVET_FOR_HAAND)


def _modellnavnet(rad) -> str:
    """«gemma4:e4b, lokal»: modellen og tjenesten, som eksempelet i FR-602.
    Aksjesiden og oversikten skriver det likt, etter «Modell:» (story 9.25,
    E4, gruppens svar 22.11 kl. 18:23)."""
    return f"{rad.modell}, {rad.tjeneste}"


# Story 8.2b, c (U67): et tall i teksten, delt som kontrollen deler det
# (_SIFFER i ki_kontroll.py), saa tallet som er markert, er det som er proevd
# mot grunnlaget (designregler §4). En tekst som vises, har bare hele tall fra
# grunnlaget, uten prosent (FR-603, punkt 2). Gjennomgangen av 8.2b (BH4,
# ECH4, VG5): ikke fortegn, prosent eller tusenskille, som kontrollen.
_TALL = re.compile(r"\d+(?:[.,]\d+)?")


def prikkede_tall(tekst: str) -> Markup:
    """Teksten med hvert tall i <span class="tall">, som siden gir prikket
    strek i tekstfargen (designregler §4). Teksten er alt proevd mot
    grunnlaget (FR-603), og ingenting i den endres: delene escapes hver for
    seg, saa et tegn som & aldri blir en del av et tall."""
    # Gjennomgangen av 8.2b (VG5): samme deling som kontrollen.
    deler = []
    forrige = 0
    for treff in _TALL.finditer(tekst):
        deler.append(escape(tekst[forrige : treff.start()]))
        deler.append(Markup('<span class="tall">') + escape(treff.group()) + Markup("</span>"))
        forrige = treff.end()
    deler.append(escape(tekst[forrige:]))
    return Markup("").join(deler)


# Story 8.20a (U88, gruppens svar 07.11 kl. 12:32, 4): navnet paa hver sjekk
# med fet skrift første gang det staar i teksten, som i skissen
# aksjesiden-ki-paa.png. Ubestemt og bestemt form, med stor eller liten
# forbokstav, som versjon 5 skriver dem («Trenden ga …»).
# Gjennomgangen av 8.20a (ECH6): ogsaa «trendsjekken» og «trend-sjekken», som
# kontrollen godtar, hele ordet.
SJEKKNAVN = re.compile(
    r"\b(?:trend(?:en)?|bevegelsen?|interessen?)(?:-?sjekken)?(?![\w-])",
    re.IGNORECASE,
)


def ki_tekst(tekst: str) -> Markup:
    """Teksten med tallene som i prikkede_tall og navnet paa hver sjekk i
    <strong> første gang det staar. Ingenting i teksten endres: et navn som
    staar inni et tall eller et ord, blir ikke fett."""
    deler = []
    forrige = 0
    sett = set()
    for treff in SJEKKNAVN.finditer(tekst):
        sjekk = treff.group().lower()[:5]
        if sjekk in sett:
            continue
        sett.add(sjekk)
        deler.append(prikkede_tall(tekst[forrige : treff.start()]))
        deler.append(Markup("<strong>") + escape(treff.group()) + Markup("</strong>"))
        forrige = treff.end()
    deler.append(prikkede_tall(tekst[forrige:]))
    return Markup("").join(deler)


# Story 10.6 (FR-607, utdraget 08.11 §3): «Børsdagen kort fortalt» paa
# forsiden. Tekstene uten KI-tekst staar ordrett fra utdraget.
DAGEN_UTEN = "Dagen er uten KI-tekst."
# Story 3.7 (tillegg 1): dagen har ingen rad i KI-loggen, i den ekte versjonen.
DAGEN_UTEN_MODELL = "Dagen er uten KI-tekst. Den lages når kursene hentes, på en maskin med en språkmodell."
# Story 9.34: som MODELLEN_ER_KLAR, for «Børsdagen kort fortalt».
DAGEN_MODELLEN_ER_KLAR = "Dagen er uten KI-tekst ennå. Språkmodellen er klar, og teksten kommer ved neste henting."
# T1 (gruppens svar 10.12 kl. 11:40): som MODELLEN_ER_KLAR_SENERE.
DAGEN_MODELLEN_ER_KLAR_SENERE = (
    "Dagen er uten KI-tekst. Språkmodellen er klar. KI-teksten lages fra neste henting etter kl. 22, "
    "ikke for denne dagen."
)
PERIODEN_UTEN = "Perioden er uten KI-tekst. Teksten skrives for én børsdag om gangen."
DAGEN_AV = "KI-teksten er slått av. Tabellen over viser bare det reglene har regnet ut."


@dataclass(frozen=True)
class Dagsvisning:
    """Teksten om dagen og modellen, eller ingen tekst (DAGEN_UTEN)."""

    tekst: str | None = None
    modell: str | None = None
    # Story 8.35: teksten er skrevet for hånd, ikke av en modell.
    for_haand: bool = False
    # Story 4.4: teksten er reserveteksten, laget av appen etter faste regler.
    reserve: bool = False
    # Story 8.49: grunnen naar dagen har en rad og teksten ikke vises. None
    # naar siden ikke vet den, og da staar DAGEN_UTEN.
    uten: str | None = None

    @property
    def vist(self) -> bool:
        return self.tekst is not None


def _vanlig(verdi):
    """Grunnlaget som vanlige dict paa alle nivaaer, saa et grunnlag lest fra
    loggen kan sammenlignes med et som er regnet naa. Story 10.10: en liste
    fra loggen er en tuple, og blir en liste."""
    if isinstance(verdi, Mapping):
        return {n: _vanlig(v) for n, v in verdi.items()}
    if isinstance(verdi, (list, tuple)):
        return [_vanlig(v) for v in verdi]
    return verdi


def bygg_dagsvisning(
    rad: KIRad | None, grunnlag: Mapping[str, object] | None, reserve: Reservetekst | None = None
) -> Dagsvisning:
    """Teksten om dagen vises bare naar den besto kontrollen, grunnlaget i
    raden er det samme som grunnlaget regnet av det siden viser (FR-607), og
    vakta ikke stopper den (NFR-06). Ellers er dagen uten KI-tekst.

    Story 10.10 (spoersmaal 5): en rad med promptversjon dag-1 sammenlignes
    med grunnlaget uten feltene dag-2 la til, saa tekstene fra foer
    flettingen fortsatt vises.

    Story 8.49 (gruppens svar 14.12 kl. 01:50 og 02:05): naar raden finnes,
    sier uten grunnen, som paa aksjesiden: modellen svarte ikke eller ga ingen
    tekst, kontrollen eller vakta stoppet teksten, eller grunnlaget stemmer
    ikke med det siden viser.

    Story 4.4: stoppet kontrollen teksten, vises reserveteksten naar den
    besto, med de samme vilkaarene som en KI-tekst."""
    if rad is None or grunnlag is None:
        return Dagsvisning()
    if rad.modellen_feilet:
        return Dagsvisning(uten=GRUNNER[tjenestens_grunn(rad.grunn)])
    reservetekst = _reserven(rad, reserve)
    if not rad.besto and reservetekst is None:
        return Dagsvisning(uten=UTEN_KONTROLLEN)
    grunnlag = for_promptversjon(grunnlag, rad.promptversjon)
    if rad.emne.slag != "dag" or _vanlig(rad.grunnlag) != _vanlig(grunnlag):
        return Dagsvisning(uten=DAGEN_STEMMER_IKKE)
    vist = reservetekst if reservetekst is not None else rad.tekst
    tekst = unicodedata.normalize("NFC", vist).translate(_USYNLIGE)
    if _VAKT.search(tekst):
        return Dagsvisning(uten=UTEN_KONTROLLEN if reservetekst is not None else UTEN_VAKTEN)
    if reservetekst is not None:
        return Dagsvisning(tekst=reservetekst, reserve=True)
    # Gjennomgangen (VG5): modellen og tjenesten, som paa aksjesiden (FR-602).
    return Dagsvisning(tekst=rad.tekst, modell=_modellnavnet(rad), for_haand=rad.modell == SKREVET_FOR_HAAND)


def ki_paa(kapsel: str | None) -> bool:
    """Bryteren: paa naar kapselen mangler eller sier paa (FR-601)."""
    return kapsel != AV
