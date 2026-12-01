"""Formene teksten om én aksje kan ha - story 10.16, FR-603, NFR-06.

Gruppens svar 30.11 kl. 20:34-20:40: en tekst om én aksje bestaar bare naar
hver setning er en av formene prompten gir, og det som er fylt inn i formen,
stemmer med grunnlaget for aksjen den dagen. Story 10.12 proevde aa lukke
kontrollen med en liste over ord og en regel for tallenes plass, og to
gjennomganger fant nye setninger hver gang. Her er det omvendt: kontrollen
kjenner setningene som er lov, og alt annet stoppes, slik kontroller_dagen i
ki_dagen.py gjoer for teksten om dagen.

Formene staar her, paa ett sted. Prompten (ki_prompt.py) bygger reglene av
dem og gir hver form ordrett (promptversjon 7, gruppens svar 01.12 kl.
10:07), eksempelskriveren (ki_eksempel.py) skriver dem, og kontrollen
(ki_kontroll.py) leser dem, saa prompten, eksempelteksten og kontrollen ikke
kan si ulikt.

Kontrollen kaller dette punkt 5, og grunnene i KI-loggen begynner med «5:».
FR-603 i prd.md kaller det punkt 6, «Formene» (gjennomgangen, BL1).

Formene (promptversjon 7):

- én setning per sjekk, formen for fortegnet (SJEKKENE): trend, bevegelse og
  interesse, hver med +1, -1 og 0;
- retningen: «Signalet har en positiv retning.», med negativ eller blandet,
  og «Signalet har ingen retning.» (setning_om_retningen). Ett unntak fra
  at kontrollen bare godtar det prompten gir: retningen bestaar ogsaa med
  stor forbokstav, «en Positiv retning», fordi feltet i opplysningene har
  stor forbokstav og tekster fra versjon 6 som har bestaatt, har det
  (spesifikasjonen, «Svarene 01.12 og promptversjon 7»). «Signalet har ikke
  noen retning.» var en form i versjon 6 og er det ikke lenger;
- ordlyden om hovedindeksen (SAMME_VEI og MOTSATT_VEI);
- setningen om de siste 20 boersdagene (setning_om_retningene);
- «Aksjen gikk samme vei som hovedindeksen N av de N dagene som kunne telles
  av de siste 5 børsdagene.» (setning_om_samme_vei);
- «Den siste måneden skiftet retningen N ganger.», med «minst» foran tallet
  naar grunnlaget har merket, og «1 gang» naar tallet er 1
  (setning_om_skift). Gjennomgangen av versjon 7 (GT4): «1 ganger», som
  versjon 6 ga, er ikke lenger en form;
- merket: «Grensene er ikke målt på denne aksjen.» (MERKET).

Prompten gir ingen form for styrken, saa «Styrken er 2.» er ikke en form og
stoppes, ogsaa naar tallet er riktig (spoersmaal 1 i spesifikasjonen).

Fila er ren: ingen modell, ingen nettkall, ingen base og ingen klokke. Den
importerer ingen andre moduler i appen, saa baade ki_prompt.py og
ki_kontroll.py kan bruke den uten at importene gaar i ring (ki_eksempel.py
importerer ki_dagen.py, som importerer ki_kontroll.py).
"""

import re
from collections.abc import Mapping
from dataclasses import dataclass

# UTENFOR i ki_prompt.py gir setningen ordrett for en egen aksje som ikke er
# blant dem grensene er maalt paa.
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

# Retningen. Prompten gir én setning for hver retning (versjon 7).
MED_RETNING = "Signalet har en {retning} retning."
UTEN_RETNING = "Signalet har ingen retning."
INGEN = "ingen"
RETNINGENE = ("positiv", "negativ", "blandet")

# Story 10.2i (gruppens svar 5.11 kl. 19:13): ordlyden appen gir om
# hovedindeksen, som en hel setning. Flyttet hit fra ki_prompt.py i 10.16.
SAMME_VEI = "Aksjen gikk samme vei som hovedindeksen."
MOTSATT_VEI = "Aksjen gikk motsatt vei av hovedindeksen."

# Story 10.10: ordene i setningen om de siste 20 boersdagene, ved feltet sitt.
RETNINGSORDENE = (
    ("siste_20_positiv", "positivt"),
    ("siste_20_negativ", "negativt"),
    ("siste_20_blandet", "blandet"),
    ("siste_20_ingen", "uten retning"),
)

# De to setningene med tall som prompten gir som former med ‹ › (REGLER).
SAMME_VEI_AV_FEM = (
    "Aksjen gikk samme vei som hovedindeksen {samme_vei} av de {kunne_telles} dagene "
    "som kunne telles av de siste 5 børsdagene."
)
SKIFT = "Den siste måneden skiftet retningen {minst}{skift} {ganger}."
MINST = "minst "
# Gjennomgangen av versjon 7 (GT4): «1 gang», og «ganger» for alle andre tall.
GANGER = "ganger"
EN_GANG = "gang"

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
    skift = grunnlag["siste_måned_skift"]
    # type, ikke ==: True er lik 1 i Python, og er ikke et antall.
    ganger = EN_GANG if type(skift) is int and skift == 1 else GANGER
    return SKIFT.format(minst=minst, skift=skift, ganger=ganger)


def setning_om_retningen(grunnlag: Mapping[str, object]) -> str | None:
    """Setningen prompten gir for retningen i grunnlaget, eller None naar
    retningen ikke er en av de fire."""
    retning = str(grunnlag.get("retning", "")).lower()
    if retning == INGEN:
        return UTEN_RETNING
    if retning in RETNINGENE:
        return MED_RETNING.format(retning=retning)
    return None


def ordlyd_om_hovedindeksen(grunnlag: Mapping[str, object]) -> str | None:
    """SAMME_VEI naar aksjen og hovedindeksen begge steg eller begge falt,
    MOTSATT_VEI naar den ene steg og den andre falt, og ellers None: ogsaa
    naar en av dem var uendret eller mangler."""
    aksjen, indeksen = grunnlag.get("aksjen"), grunnlag.get("hovedindeksen")
    if aksjen not in ("steg", "falt") or indeksen not in ("steg", "falt"):
        return None
    return SAMME_VEI if aksjen == indeksen else MOTSATT_VEI


def setning_om_retningene(grunnlag: Mapping[str, object]) -> str | None:
    """Setningen om retningene de siste 20 boersdagene, med bare retningene
    som ikke er 0, eller None uten moenster 1."""
    vurdert = grunnlag.get("siste_20_vurdert")
    deler = [f"{ord_} {grunnlag[felt]}" for felt, ord_ in RETNINGSORDENE if grunnlag.get(felt)]
    if not vurdert or not deler:
        return None
    start = "Av de siste 20 børsdagene" if vurdert == 20 else f"Av de {vurdert} vurderte børsdagene av de siste 20"
    oppramsing = deler[0] if len(deler) == 1 else ", ".join(deler[:-1]) + " og " + deler[-1]
    return f"{start} var signalet {oppramsing}."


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
# Unntaket: retningen ogsaa med stor forbokstav, som feltet i opplysningene.
_M_RETNING = _moenster(MED_RETNING, retning="(" + "|".join(f"[{r[0].upper()}{r[0]}]{r[1:]}" for r in RETNINGENE) + ")")
_M_SAMME_VEI = _moenster(SAMME_VEI_AV_FEM, samme_vei=_N, kunne_telles=_N)
_M_SKIFT = _moenster(SKIFT, minst="(" + re.escape(MINST) + ")?", skift=_N, ganger="(?:" + EN_GANG + "|" + GANGER + ")")
# Setningen om de siste 20 kjennes paa starten og ordene i RETNINGSORDENE.
# Om den stemmer, avgjoeres ved aa sammenligne med setning_om_retningene.
_LEDD = "(?:" + "|".join(re.escape(ord_) for _felt, ord_ in RETNINGSORDENE) + r") \d{1,4}"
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


def faste_setninger() -> dict[str, Form]:
    """De faste setningene kontrollen kjenner, med formen hver av dem er:
    de ni for sjekkene, merket, de to ordlydene om hovedindeksen og
    setningen for retningen Ingen. Prompten gir hver av dem ordrett
    (gjennomgangen av versjon 7, TH1). Bygges ved hvert kall, saa en endret
    form i SJEKKENE foelger med."""
    faste = {form: Form(navn, (fortegn,)) for navn, former in SJEKKENE.items() for fortegn, form in former.items()}
    faste[MERKET] = Form(MERKE)
    faste[SAMME_VEI] = Form(HOVEDINDEKSEN, (SAMME_VEI,))
    faste[MOTSATT_VEI] = Form(HOVEDINDEKSEN, (MOTSATT_VEI,))
    faste[UTEN_RETNING] = Form(RETNINGEN, (INGEN,))
    return faste


# Formene med noe fylt inn: navnet, moensteret og hva som leses ut av treffet.
FORMENE_MED_INNHOLD = (
    (RETNINGEN, _M_RETNING, lambda treff: (treff.group(1).lower(),)),
    (SISTE_20, _M_SISTE_20, lambda treff: (treff.group(0),)),
    (SISTE_5, _M_SAMME_VEI, lambda treff: (treff.group(1), treff.group(2))),
    (SISTE_MAANED, _M_SKIFT, lambda treff: (bool(treff.group(1)), treff.group(2))),
)


def les_setning(setning: str) -> Form | None:
    """Formen setningen er, med det som er fylt inn, eller None naar den
    ikke er en av formene. Setningen maa vaere formen ordrett, fra stor
    forbokstav til punktum. Bare de faste setningene og formene med innhold
    leses, saa en ny form maa inn i en av de to (TH1)."""
    if (fast := faste_setninger().get(setning)) is not None:
        return fast
    for navn, moenster, les in FORMENE_MED_INNHOLD:
        if treff := moenster.fullmatch(setning):
            return Form(navn, les(treff))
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
