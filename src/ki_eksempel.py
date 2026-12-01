"""Eksempeltekster uten modell - story 10.10, FR-602, FR-603, AD-8.

Ollama skulle ikke startes i 10.10, saa demotekstene i de nye formene
(promptversjon 6 og dag-2) lages av denne skriveren, ikke av Gemma
(spoersmaal 6 i spec-10-10-rikere-ki-tekster.md). Den oppfyller porten Modell
i ki_modell.py, leser opplysningene i prompten og skriver formene fra
reglene ordrett, med tallene og navnene fra opplysningene. Fra story 10.16
er formene for én aksje de i promptversjon 7 (ki_formene.py). Den finner
ingenting selv. Testene bruker den som falsk modell, og kontrollen (FR-603)
leser tekstene som om en modell hadde skrevet dem.

Merket paa siden er modellnavnet, MODELLNAVN, saa ingen tekst ser ut som
den er laget av Gemma (FR-602). Ingen nettkall, ingen fil og ingen klokke.
"""

import json
from collections.abc import Mapping

from ki_dagen import AV_BRANSJENE

# Story 10.16: formene staar i ki_formene.py, saa eksempelteksten og
# kontrollen (ki_kontroll.py) bruker de samme setningene.
from ki_formene import MERKET, SJEKKENE, setning_om_retningen, setning_om_samme_vei, setning_om_skift
from ki_modell import Modellsvar
from ki_prompt import setning_om_retningene

MODELLNAVN = "eksempeltekst"
TJENESTE = "lokal"

_OPPLYSNINGENE = "\nOpplysningene:\n"
_ORDLYDEN = "Ordlyden om hovedindeksen: "


def opplysningene(prompt: str) -> tuple[dict, str | None]:
    """Opplysningene i prompten som dict, og ordlyden om hovedindeksen naar
    prompten har den."""
    _, _, etter = prompt.partition(_OPPLYSNINGENE)
    linjer = etter.split("\n")
    grunnlag = json.loads(linjer[0])
    ordlyd = next((linje[len(_ORDLYDEN) :] for linje in linjer[1:] if linje.startswith(_ORDLYDEN)), None)
    return grunnlag, ordlyd


def _og(deler: list[str]) -> str:
    """«a», «a og b», «a, b og c»."""
    return deler[0] if len(deler) == 1 else ", ".join(deler[:-1]) + " og " + deler[-1]


def tekst_om_aksjen(grunnlag: Mapping[str, object], ordlyd: str | None = None) -> str:
    """Formene i promptversjon 7 for én aksje, i rekkefoelgen reglene gir
    dem: én setning per sjekk, retningen, merket og ordlyden om
    hovedindeksen naar de finnes, og én setning per moenster, uten tall som
    er 0."""
    setninger = [SJEKKENE[navn][grunnlag[navn]] for navn in ("trend", "bevegelse", "interesse")]
    # Story 10.16, promptversjon 7: setningen om retningen, etter sjekkene.
    if retningen := setning_om_retningen(grunnlag):
        setninger.append(retningen)
    if grunnlag.get("merke"):
        setninger.append(MERKET)
    if ordlyd:
        setninger.append(ordlyd)
    # Story 10.10: den ferdige setningen appen gir i prompten (ki_prompt.py).
    setning = setning_om_retningene(grunnlag)
    if setning:
        setninger.append(setning)
    # Story 10.16: de to setningene med tall kommer fra ki_formene.py.
    for setning in (setning_om_samme_vei(grunnlag), setning_om_skift(grunnlag)):
        if setning:
            setninger.append(setning)
    return " ".join(setninger)


def tekst_om_dagen(grunnlag: Mapping[str, object]) -> str:
    """Formene i promptversjon dag-3 (story 10.11: «mest» med
    AV_BRANSJENE), i rekkefoelgen fra svaret 11.11 kl. 19:30: hovedindeksen, de siste fem boersdagene, bedre enn indeksen, de som
    skilte seg ut med antallet mot vanlig rett etter, navnene, og til slutt
    bransjene. Bare feltene som finnes, og ingen retning med 0."""
    setninger = []
    ukedag = grunnlag["ukedag"]
    indeksen = grunnlag.get("hovedindeksen")
    if indeksen == "uendret":
        setninger.append(f"Hovedindeksen var uendret {ukedag}.")
    elif indeksen in ("steg", "falt"):
        setninger.append(f"Hovedindeksen {indeksen} {ukedag}.")
    uka = grunnlag.get("hovedindeksen_uka")
    if uka == "uendret":
        setninger.append("De siste fem børsdagene var hovedindeksen uendret.")
    elif uka in ("steg", "falt"):
        setninger.append(f"De siste fem børsdagene {uka} hovedindeksen.")
    if "bedre_enn_indeksen" in grunnlag:
        setninger.append(
            f"{grunnlag['bedre_enn_indeksen']} av {grunnlag['med_kurs']} aksjer gjorde det bedre enn indeksen."
        )
    ut = grunnlag["skilte_seg_ut"]
    if not ut:
        setninger.append("Ingen aksjer skilte seg ut.")
    else:
        retninger = []
        for felt, ord_ in (
            ("skilte_seg_ut_positiv", "positiv"),
            ("skilte_seg_ut_negativ", "negativ"),
            ("skilte_seg_ut_blandet", "blandet"),
        ):
            if grunnlag.get(felt):
                retninger.append(f"{grunnlag[felt]} {'med ' if not retninger else ''}{ord_}")
        retninger[0] += " retning"
        setninger.append(f"{ut} skilte seg ut: {_og(retninger)}.")
    if "skilte_seg_ut_vanlig" in grunnlag:
        mot = {"flere": "flere enn", "færre": "færre enn", "like mange": "like mange som"}[
            grunnlag["skilte_seg_ut_mot_vanlig"]
        ]
        setninger.append(f"Det var {mot} vanlig: snittet de siste 20 børsdagene er {grunnlag['skilte_seg_ut_vanlig']}.")
    navnene = [f"{n['navn']} ({n['styrke']} av 3, {n['retning']})" for n in grunnlag.get("skilte_seg_ut_navn") or ()]
    if navnene:
        if grunnlag.get("skilte_seg_ut_andre"):
            navnene.append(f"{grunnlag['skilte_seg_ut_andre']} andre")
        setninger.append(f"Blant dem var {_og(navnene)}.")
    if "bransje_mest_opp" in grunnlag:
        setninger.append(f"I snitt steg {str(grunnlag['bransje_mest_opp']).lower()} mest {AV_BRANSJENE}.")
    if "bransje_mest_ned" in grunnlag:
        setninger.append(f"I snitt falt {str(grunnlag['bransje_mest_ned']).lower()} mest {AV_BRANSJENE}.")
    return " ".join(setninger)


class EksempelModell:
    """Porten Modell uten modell: teksten er formene fra reglene, med
    opplysningene i prompten. Teksten om dagen kjennes paa feltet aksjer."""

    tjeneste = TJENESTE
    modell = MODELLNAVN

    def __init__(self) -> None:
        self.promptene: list[str] = []

    def lag_tekst(self, prompt: str) -> Modellsvar:
        self.promptene.append(prompt)
        grunnlag, ordlyd = opplysningene(prompt)
        tekst = tekst_om_dagen(grunnlag) if "aksjer" in grunnlag else tekst_om_aksjen(grunnlag, ordlyd)
        return Modellsvar(tekst=tekst, modell=MODELLNAVN)
