"""Formene teksten om én aksje kan ha - story 10.16, FR-603, NFR-06.

Gruppens svar 30.11 kl. 20:34-20:40: en tekst om én aksje bestaar bare naar
hver setning er en av formene prompten gir, og det som er fylt inn i formen,
stemmer med grunnlaget for aksjen den dagen. Story 10.12 proevde aa lukke
kontrollen med en liste over ord og en regel for tallenes plass, og to
gjennomganger fant nye setninger hver gang. Her er det omvendt: kontrollen
kjenner setningene som er lov, og alt annet stoppes, slik kontroller_dagen i
ki_dagen.py gjoer for teksten om dagen.

Formene staar her, paa ett sted. Prompten (ki_prompt.py) gir ordlyden om
hovedindeksen og setningen om de siste 20 boersdagene, og eksempelskriveren
(ki_eksempel.py) henter SJEKKENE, MERKET og de to setningene med tall herfra,
saa prompten, eksempelteksten og kontrollen ikke kan si ulikt.

Kontrollen kaller dette punkt 5, og grunnene i KI-loggen begynner med «5:».
FR-603 i prd.md kaller det punkt 6, «Formene» (gjennomgangen, BL1).

Formene (promptversjon 6):

- én setning per sjekk, formen for fortegnet (SJEKKENE): trend, bevegelse og
  interesse, hver med +1, -1 og 0;
- retningen: «Signalet har en positiv retning.», med negativ eller blandet,
  ogsaa med stor forbokstav i retningen, og «Signalet har ingen retning.»
  eller «Signalet har ikke noen retning.». Prompten gir ingen form for
  retningen: de foerste er setningene i tekstene som har bestaatt i
  KI-loggen (maalt 30.11 og 01.12), og den siste er fra linja i prompten om
  retningen Ingen (gjennomgangen, GT2, spoersmaal 8 i spesifikasjonen);
- ordlyden om hovedindeksen (SAMME_VEI og MOTSATT_VEI i ki_prompt.py);
- setningen om de siste 20 boersdagene (setning_om_retningene i ki_prompt.py);
- «Aksjen gikk samme vei som hovedindeksen N av de N dagene som kunne telles
  av de siste 5 børsdagene.» (setning_om_samme_vei);
- «Den siste måneden skiftet retningen N ganger.», med «minst» foran tallet
  naar grunnlaget har merket (setning_om_skift);
- merket: «Grensene er ikke målt på denne aksjen.» (MERKET).

Prompten gir ingen form for styrken, saa «Styrken er 2.» er ikke en form og
stoppes, ogsaa naar tallet er riktig (spoersmaal 1 i spesifikasjonen).

Fila er ren: ingen modell, ingen nettkall, ingen base og ingen klokke. Den
importerer bare ki_prompt.py, saa ki_kontroll.py kan bruke den uten at
importene gaar i ring (ki_eksempel.py importerer ki_dagen.py, som importerer
ki_kontroll.py).
"""

import re
from collections.abc import Mapping
from dataclasses import dataclass

from ki_prompt import _RETNINGSORDENE, MOTSATT_VEI, SAMME_VEI, ordlyd_om_hovedindeksen, setning_om_retningene

# UTENFOR i ki_prompt.py: aksjen er ikke blant dem grensene er maalt paa.
MERKET = "Grensene er ikke målt på denne aksjen."

SJEKKENE = {
    "trend": {
        1: "Trenden ga et positivt utslag fordi kursen ligger over snittet for de siste 50 børsdagene.",
        -1: "Trenden ga et negativt utslag fordi kursen ligger under snittet for de siste 50 børsdagene.",
        0: "Trenden ga ikke utslag fordi kursen ligger nær snittet for de siste 50 børsdagene.",
    },
    "bevegelse": {
        1: "Bevegelsen ga et positivt utslag fordi kursen steg mer enn den vanligvis svinger.",
        -1: "Bevegelsen ga et negativt utslag fordi kursen falt mer enn den vanligvis svinger.",
        0: "Bevegelsen ga ikke utslag fordi dagens endring ikke var stor.",
    },
    "interesse": {
        1: "Interessen ga et positivt utslag fordi det ble handlet mer enn vanlig på en dag kursen steg.",
        -1: "Interessen ga et negativt utslag fordi det ble handlet mer enn vanlig på en dag kursen falt.",
        0: "Interessen ga ikke utslag fordi det ikke ble handlet mye mer enn vanlig.",
    },
}

# Retningen. Tekstene som har bestaatt, har «en positiv retning» og «en
# Positiv retning» (maalt 30.11), og prompten sier «Når retningen er Ingen,
# skriv at signalet ikke har noen retning».
MED_RETNING = "Signalet har en {retning} retning."
UTEN_RETNING = ("Signalet har ingen retning.", "Signalet har ikke noen retning.")
INGEN = "ingen"
RETNINGENE = ("positiv", "negativ", "blandet")

# De to setningene med tall som prompten gir som former med ‹ › (REGLER).
SAMME_VEI_AV_FEM = (
    "Aksjen gikk samme vei som hovedindeksen {samme_vei} av de {kunne_telles} dagene "
    "som kunne telles av de siste 5 børsdagene."
)
SKIFT = "Den siste måneden skiftet retningen {minst}{skift} ganger."
MINST = "minst "

# Navnene paa formene, slik grunnene i kontrollen sier dem.
RETNINGEN = "retningen"
HOVEDINDEKSEN = "ordlyden om hovedindeksen"
SISTE_20 = "setningen om de siste 20 børsdagene"
SISTE_5 = "setningen om de siste 5 børsdagene"
SISTE_MAANED = "setningen om den siste måneden"
MERKE = "merket"


def setning_om_samme_vei(grunnlag: Mapping[str, object]) -> str | None:
    """Setningen om de siste 5 boersdagene, eller None naar feltet mangler
    eller er 0 (tall som er 0, tas ikke med)."""
    if not grunnlag.get("siste_5_samme_vei"):
        return None
    # Gjennomgangen (BL3): .get for antallet som kunne telles, saa kontrollen
    # stopper setningen for et grunnlag uten feltet i stedet for aa kaste.
    return SAMME_VEI_AV_FEM.format(
        samme_vei=grunnlag["siste_5_samme_vei"], kunne_telles=grunnlag.get("siste_5_kunne_telles")
    )


def setning_om_skift(grunnlag: Mapping[str, object]) -> str | None:
    """Setningen om den siste maaneden, med «minst» naar grunnlaget har
    merket, eller None naar feltet mangler eller er 0."""
    if not grunnlag.get("siste_måned_skift"):
        return None
    minst = MINST if grunnlag.get("siste_måned_merke") else ""
    return SKIFT.format(minst=minst, skift=grunnlag["siste_måned_skift"])


def setning_om_retningen(grunnlag: Mapping[str, object]) -> tuple[str, ...]:
    """Setningene som sier retningen i grunnlaget: én for Positiv, Negativ
    og Blandet, og de to i UTEN_RETNING for Ingen."""
    retning = str(grunnlag.get("retning", "")).lower()
    if retning == INGEN:
        return UTEN_RETNING
    if retning in RETNINGENE:
        return (MED_RETNING.format(retning=retning),)
    return ()


@dataclass(frozen=True)
class Form:
    """Én setning lest som en form: navnet paa formen og det som er fylt inn."""

    navn: str
    verdier: tuple = ()


def _moenster(mal: str, **felter: str) -> re.Pattern[str]:
    """Malen ordrett, med et moenster der hvert felt staar."""
    deler = re.split(r"(\{\w+\})", mal)
    return re.compile("".join(felter[d[1:-1]] if d.startswith("{") else re.escape(d) for d in deler))


_N = r"(\d{1,4})"
_M_RETNING = _moenster(MED_RETNING, retning="(" + "|".join(f"[{r[0].upper()}{r[0]}]{r[1:]}" for r in RETNINGENE) + ")")
_M_SAMME_VEI = _moenster(SAMME_VEI_AV_FEM, samme_vei=_N, kunne_telles=_N)
_M_SKIFT = _moenster(SKIFT, minst="(" + re.escape(MINST) + ")?", skift=_N)
# Setningen om de siste 20 kjennes paa starten og ordene fra ki_prompt.py.
# Om den stemmer, avgjoeres ved aa sammenligne med setning_om_retningene.
_LEDD = "(?:" + "|".join(re.escape(ord_) for _felt, ord_ in _RETNINGSORDENE) + r") \d{1,4}"
_M_SISTE_20 = re.compile(
    r"Av de (?:siste 20 børsdagene|\d{1,4} vurderte børsdagene av de siste 20) var signalet "
    + _LEDD
    + r"(?:(?:, | og )"
    + _LEDD
    + r")*\."
)


def del_i_setninger(tekst: str) -> list[str]:
    """Setningene i teksten, delt paa hvitt rom etter punktum, utropstegn
    eller spoersmaalstegn. Hvitt rom inne i en setning leses som ett
    mellomrom, saa et linjeskift ikke skjuler en form. Teksten skal vaere
    normalisert (normaliser i ki_kontroll.py)."""
    return [" ".join(setning.split()) for setning in re.split(r"(?<=[.!?])\s+", tekst.strip()) if setning.strip()]


def les_setning(setning: str) -> Form | None:
    """Formen setningen er, med det som er fylt inn, eller None naar den
    ikke er en av formene. Setningen maa vaere formen ordrett, fra stor
    forbokstav til punktum."""
    for navn, former in SJEKKENE.items():
        for fortegn, form in former.items():
            if setning == form:
                return Form(navn, (fortegn,))
    if setning == MERKET:
        return Form(MERKE)
    if setning in (SAMME_VEI, MOTSATT_VEI):
        return Form(HOVEDINDEKSEN, (setning,))
    if setning in UTEN_RETNING:
        return Form(RETNINGEN, (INGEN,))
    if treff := _M_RETNING.fullmatch(setning):
        return Form(RETNINGEN, (treff.group(1).lower(),))
    if _M_SISTE_20.fullmatch(setning):
        return Form(SISTE_20, (setning,))
    if treff := _M_SAMME_VEI.fullmatch(setning):
        return Form(SISTE_5, (treff.group(1), treff.group(2)))
    if treff := _M_SKIFT.fullmatch(setning):
        return Form(SISTE_MAANED, (bool(treff.group(1)), treff.group(2)))
    return None


def _stemmer(form: Form, setning: str, grunnlag: Mapping[str, object]) -> str | None:
    """None naar det som er fylt inn i formen, stemmer med grunnlaget, og
    ellers hva grunnlaget sier."""
    if form.navn in SJEKKENE:
        verdi = grunnlag.get(form.navn)
        if type(verdi) is not int:
            return "grunnlaget sier ingenting om sjekken"
        return None if verdi == form.verdier[0] else f"grunnlaget sier {verdi}"
    if form.navn == MERKE:
        return None if grunnlag.get("merke") else "grunnlaget har ikke merke"
    if form.navn == HOVEDINDEKSEN:
        ordlyd = ordlyd_om_hovedindeksen(grunnlag)
        if ordlyd is None:
            return "grunnlaget gir ingen ordlyd"
        return None if setning == ordlyd else "grunnlaget gir den andre ordlyden"
    if form.navn == RETNINGEN:
        retning = str(grunnlag.get("retning", "")).lower()
        return None if form.verdier[0] == retning else f"regelen sier {grunnlag.get('retning')}"
    if form.navn == SISTE_20:
        ventet = setning_om_retningene(grunnlag)
    elif form.navn == SISTE_5:
        ventet = setning_om_samme_vei(grunnlag)
    else:
        ventet = setning_om_skift(grunnlag)
        if ventet is not None and form.verdier[0] != bool(grunnlag.get("siste_måned_merke")):
            return "«minst» bare med siste_måned_merke, og da alltid"
    if ventet is None:
        return "grunnlaget har ikke mønsteret"
    return None if setning == ventet else f"grunnlaget gir «{ventet}»"


def _klippet(setning: str, lengde: int = 60) -> str:
    return setning if len(setning) <= lengde else setning[:lengde] + "…"


def grunner_fra_formene(tekst: str, grunnlag: Mapping[str, object]) -> list[str]:
    """Punkt 5 i kontrollen: hver setning er en av formene, det som er fylt
    inn, stemmer med grunnlaget, og hver form staar hoeyst én gang. Teksten
    skal vaere normalisert. Gir grunnene, tom liste naar teksten bestaar."""
    setninger = del_i_setninger(tekst)
    if not setninger:
        return ["5: teksten har ingen setning"]
    grunner: list[str] = []
    sett: set[str] = set()
    for setning in setninger:
        form = les_setning(setning)
        if form is None:
            grunner.append(f"5: setningen «{_klippet(setning)}» er ikke en av formene")
            continue
        if form.navn in sett:
            grunner.append(f"5: {_navnet(form)} står mer enn én gang")
        sett.add(form.navn)
        if (grunn := _stemmer(form, setning, grunnlag)) is not None:
            grunner.append(f"5: {_navnet(form)} «{_klippet(setning)}», {grunn}")
    return grunner


def _navnet(form: Form) -> str:
    return f"formen for {form.navn}" if form.navn in SJEKKENE else form.navn
