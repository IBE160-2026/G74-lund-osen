"""KI-oppsettet - story 8.38 (AK33-AK37, del 3 av 8.38, gruppens svar 05.12
kl. 22:50 og 23:03, og svarene 09.12 kl. 20:50 på spørsmål 9 og 10).

Appen deler en KI-tekst som alt har bestått kontrollen, i deler med små
overskrifter, og viser aksjene og retningene med de samme merkene som
tabellen. Ordene er de samme som i teksten: oppsettet leser bare
setningene, og prompten, formene og kontrollen (ki_prompt.py,
ki_formene.py, ki_kontroll.py og REGLER_DAGEN og kontroller_dagen i
ki_dagen.py) er uendret. Eneste unntak er «1 andre», som vises som «1
annen», også i teksten som står som før (en_annen, gruppens svar 10.12
kl. 11:40 på spørsmål 45).

Oppsettet gjøres bare når hver setning er en fast form, lest med
fullmatch (spørsmål 10). Ellers gir funksjonene None, og siden viser
teksten som før, i én <p class="ki-tekst">.

Ren logikk: fila leser ingen filer og gjør ingen kall.
"""

import re
import unicodedata
from dataclasses import dataclass

from dagene import MINST_I_BRANSJEN
from dagsgrunnlag import MIN_LISTE_EN, MIN_LISTE_FLERE
from ki_formene import (
    HOVEDINDEKSEN,
    MERKE,
    RETNINGEN,
    SISTE_5,
    SISTE_20,
    SISTE_MAANED,
    SJEKKENE,
    del_i_setninger,
    les_setning,
)
from markedsoversikt import RETNINGSVISNING, SJEKKBOKSTAVER, Retningsvisning
from signalberegning import BLANDET, INGEN, NEGATIV, POSITIV

ANTALL_SJEKKER = 3

# Webserveren importerer ingen modell (AD-10, test_ki_visning.py), og
# ki_dagen.py og ki_kontroll.py importerer modellen. Derfor står slutten av
# formene med «mest» og normaliseringen her, likt som der; en test holder dem
# like (test_ki_oppsettet_8_38.py).
_SOM_ORD = {2: "to", 3: "tre", 4: "fire", 5: "fem"}
AV_BRANSJENE = f"av bransjene med minst {_SOM_ORD[MINST_I_BRANSJEN]} aksjer"
_USYNLIGE = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff"))


def normaliser(tekst: str) -> str:
    """NFC og uten myk bindestrek og usynlige tegn, som i ki_kontroll.py."""
    return unicodedata.normalize("NFC", tekst).translate(_USYNLIGE)


_BOKSTAV = {felt: bokstav for bokstav, felt in SJEKKBOKSTAVER}
_RETNING = {"positiv": POSITIV, "negativ": NEGATIV, "blandet": BLANDET, "ingen": INGEN}

# Overskriftene (del 3 og spørsmål 9).
BOERSEN = "Børsen"
SKILTE_SEG_UT = "Skilte seg ut"
BRANSJENE = "Bransjene"
# Story 8.42 (spørsmål 31, gruppens svar 11.12 kl. 20:20): «Sjekkene» er
# navnet på hjelpen for regelforklaringen, så KI-delen heter «Om sjekkene».
SJEKKENE_OVERSKRIFT = "Om sjekkene"
RETNINGEN_OVERSKRIFT = "Retningen"
SISTE_20_OVERSKRIFT = "De siste 20 børsdagene"
# Story 8.54 (f, gruppens svar 20.12 kl. 21:57): setningen om skiftene den siste
# måneden står i en egen bolk etter de siste 20 børsdagene.
SISTE_MAANED_OVERSKRIFT = "Den siste måneden"
HOVEDINDEKSEN_OVERSKRIFT = "Hovedindeksen"


@dataclass(frozen=True)
class Punkt:
    """En aksje i lista over dem som skilte seg ut, med merkene fra tabellen."""

    navn: str
    styrke: int
    retning: Retningsvisning


@dataclass(frozen=True)
class Linje:
    """En linje i en del: teksten, et merke foran den (en brikke for en sjekk
    eller retningen), eller en liste med aksjer eller retninger.

    brikke er (bokstav, felt, verdi) som brikker() i _brikker.html.
    retninger er (retning, tekst) for «positivt 12» i setningen om de siste
    20 børsdagene. Tekstene etter lista (slutt) står etter den."""

    tekst: str = ""
    brikke: tuple[str, str, str] | None = None
    retning: Retningsvisning | None = None
    aksjer: tuple[Punkt, ...] = ()
    andre: str = ""
    retninger: tuple[tuple[Retningsvisning, str], ...] = ()
    slutt: str = ""


@dataclass(frozen=True)
class Del:
    overskrift: str
    linjer: tuple[Linje, ...]


@dataclass(frozen=True)
class Oppsett:
    """Delene i rekkefølge, og merket over dem (spørsmål 9)."""

    deler: tuple[Del, ...]
    merket: str = ""


def andre(antall: str) -> str:
    """«1 annen», ellers «N andre» (AK34, AK35)."""
    return f"{antall} annen" if antall == "1" else f"{antall} andre"


# Gruppens svar 10.12 kl. 11:40 på spørsmål 45 (ECH6): når teksten om dagen
# står som før, byttes bare «og 1 andre» etter lista, der det står etter
# parentesen for den siste aksjen. Et navn har ingen parentes (_AKSJE), så
# «andre» eller «annen» inne i et navn byttes ikke.
_EN_ANDRE = re.compile(r"\) og 1 andre(?![\w-])")


def en_annen(tekst: str | None) -> str | None:
    """Teksten med «) og 1 andre» som «) og 1 annen», ellers uendret."""
    return _EN_ANDRE.sub(") og 1 annen", tekst) if tekst else tekst


# --- Lista over aksjer: «Navn (3 av 3, negativ)» ------------------------------

_AKSJE = re.compile(r"(?P<navn>[^,()]+?) \((?P<styrke>\d) av 3, (?P<retning>positiv|negativ|blandet)\)")


def les_aksjene(tekst: str) -> tuple[tuple[Punkt, ...], str] | None:
    """Aksjene og antallet andre i «A (3 av 3, negativ), B (2 av 3, positiv)
    og 5 andre», eller None når teksten ikke er akkurat den formen."""
    punkter = []
    rest = tekst
    antall_andre = ""
    while True:
        treff = _AKSJE.match(rest)
        if not treff:
            return None
        retning = RETNINGSVISNING[_RETNING[treff["retning"]]]
        punkter.append(Punkt(treff["navn"], int(treff["styrke"]), retning))
        rest = rest[treff.end() :]
        if not rest:
            break
        if m := re.fullmatch(r" og (\d{1,4}) andre", rest):
            antall_andre = m[1]
            break
        if rest.startswith(", "):
            rest = rest[2:]
        elif rest.startswith(" og "):
            rest = rest[4:]
        else:
            return None
    # Teksten skal være akkurat den samme som den lages (setning_om_navnene).
    deler = [f"{p.navn} ({p.styrke} av 3, {p.retning.tekst.lower()})" for p in punkter]
    if antall_andre:
        deler.append(f"{antall_andre} andre")
    laget = deler[0] if len(deler) == 1 else ", ".join(deler[:-1]) + " og " + deler[-1]
    return (tuple(punkter), antall_andre) if laget == tekst else None


# --- Teksten om dagen («Børsdagen kort fortalt») ------------------------------

_UKEDAG = r"(?:mandag|tirsdag|onsdag|torsdag|fredag|lørdag|søndag)"
_N = r"\d{1,4}"
# Story 8.54 (b, gruppens svar 20.12 kl. 21:57): bransjen kan ha stor
# forbokstav, som kontrollen godtar, og vises med små bokstaver (_smaa_bransjer).
_BRANSJENAVN = r"[A-ZÆØÅa-zæøå][a-zæøå]+(?:[ -](?:og )?[a-zæøå]+)?"
_RETNINGSLEDD = rf"{_N} (?:med )?(?:positiv|negativ|blandet)(?: retning)?"
_DAGENS_FORMER = (
    (BOERSEN, re.compile(rf"Hovedindeksen (?:steg|falt|var uendret) {_UKEDAG}\.")),
    (
        BOERSEN,
        re.compile(r"De siste fem børsdagene (?:steg hovedindeksen|falt hovedindeksen|var hovedindeksen uendret)\."),
    ),
    (BOERSEN, re.compile(rf"{_N} av {_N} aksjer gjorde det bedre enn indeksen\.")),
    (
        SKILTE_SEG_UT,
        re.compile(
            rf"{_N} skilte seg ut: {_RETNINGSLEDD}(?:(?:, | og ){_RETNINGSLEDD})*\.|Ingen aksjer skilte seg ut\."
        ),
    ),
    (
        SKILTE_SEG_UT,
        re.compile(rf"Det var (?:flere enn|færre enn|like mange som) vanlig: snittet de siste 20 børsdagene er {_N}\."),
    ),
    (BRANSJENE, re.compile(rf"I snitt (?:steg|falt) (?P<bransje>{_BRANSJENAVN}) mest {re.escape(AV_BRANSJENE)}\.")),
    (BRANSJENE, re.compile(rf"I (?P<bransje>{_BRANSJENAVN}) steg {_N} av {_N} aksjer\.")),
)
_BLANT = re.compile(r"Blant dem var (.+)\.")


def _smaa_bransjer(treff: re.Match) -> str:
    """Setningen med bransjen med små bokstaver, som kontrollen og
    reserveteksten skriver den (story 8.54, b)."""
    if "bransje" not in treff.re.groupindex:
        return treff.group(0)
    start, slutt = treff.span("bransje")
    return treff.string[:start] + treff["bransje"].lower() + treff.string[slutt:]


def dagens_oppsett(tekst: str | None) -> Oppsett | None:
    """Teksten om dagen i «Børsen», «Skilte seg ut» og «Bransjene» (AK33),
    med aksjene i «Blant dem var …» én per linje (AK34). None når en setning
    ikke er en av formene i REGLER_DAGEN (spørsmål 10)."""
    if not tekst:
        return None
    deler: dict[str, list[Linje]] = {BOERSEN: [], SKILTE_SEG_UT: [], BRANSJENE: []}
    for setning in del_i_setninger(normaliser(tekst)):
        if (blant := _BLANT.fullmatch(setning)) is not None:
            lest = les_aksjene(blant[1])
            if lest is None:
                return None
            aksjer, antall = lest
            deler[SKILTE_SEG_UT].append(
                Linje(tekst="Blant dem var", aksjer=aksjer, andre=andre(antall) if antall else "", slutt=".")
            )
            continue
        for del_, form in _DAGENS_FORMER:
            if treff := form.fullmatch(setning):
                deler[del_].append(Linje(tekst=_smaa_bransjer(treff)))
                break
        else:
            return None
    # Gjennomgangen av 8.38 (ECH5): uten deler står teksten som før.
    fylte = tuple(Del(navn, tuple(linjer)) for navn, linjer in deler.items() if linjer)
    return Oppsett(fylte) if fylte else None


# Story 8.53 (gruppens svar 20.12 kl. 21:23): setningen først og lista etter
# kolon, som dagsgrunnlag.min_liste_linje skriver den. Var «I Min liste skilte
# (.+) seg ut\.».
_MIN_LISTE = re.compile(rf"({re.escape(MIN_LISTE_EN)}|{re.escape(MIN_LISTE_FLERE)}) (.+)\.")


def min_liste_oppsett(linje: str | None) -> Linje | None:
    """Linja appen skriver om Min liste, med samme liste og merker (AK35).
    None for «Ingen av aksjene i Min liste skilte seg ut.» og en linje uten
    lista, som da står som før. Story 8.53: ingen tekst etter siste navn."""
    if not linje or not (treff := _MIN_LISTE.fullmatch(linje)):
        return None
    # Gjennomgangen av 8.38 (ECH6): bare «og 1 annen» til slutt, ikke «annen»
    # inne i et navn.
    lest = les_aksjene(re.sub(r" og 1 annen$", " og 1 andre", treff[2]))
    if lest is None:
        return None
    aksjer, antall = lest
    return Linje(tekst=treff[1], aksjer=aksjer, andre=andre(antall) if antall else "", slutt="")


# --- Teksten om aksjen («Signalet forklart») ----------------------------------

_SISTE_20 = re.compile(
    r"(Av de (?:siste 20 børsdagene|\d{1,4} vurderte børsdagene av de siste 20) var signalet) (.+)\."
)
_RETNINGSORD = {"positivt": POSITIV, "negativt": NEGATIV, "blandet": BLANDET, "uten retning": INGEN}


def _retningene(oppramsing: str) -> tuple[tuple[Retningsvisning, str], ...] | None:
    ledd = re.split(r", | og ", oppramsing)
    ut = []
    for l in ledd:
        treff = re.fullmatch(r"(positivt|negativt|blandet|uten retning) (\d{1,4})", l)
        if not treff:
            return None
        ut.append((RETNINGSVISNING[_RETNINGSORD[treff[1]]], l))
    return tuple(ut)


def aksjens_oppsett(tekst: str | None) -> Oppsett | None:
    """Teksten om aksjen i «Om sjekkene», «Retningen», «De siste 20
    børsdagene», «Den siste måneden» (story 8.54, f) og «Hovedindeksen»
    (AK36, spørsmål 9). Merket står over delene. None når en setning ikke er en av formene (ki_formene.les_setning)."""
    if not tekst:
        return None
    merket = ""
    deler: dict[str, list[Linje]] = {
        SJEKKENE_OVERSKRIFT: [],
        RETNINGEN_OVERSKRIFT: [],
        SISTE_20_OVERSKRIFT: [],
        SISTE_MAANED_OVERSKRIFT: [],
        HOVEDINDEKSEN_OVERSKRIFT: [],
    }
    for setning in del_i_setninger(normaliser(tekst)):
        form = les_setning(setning)
        if form is None:
            return None
        if form.navn == MERKE:
            merket = setning
        elif form.navn in SJEKKENE:
            verdi = form.verdier[0]
            fortegn = "+1" if verdi > 0 else "-1" if verdi < 0 else "0"
            deler[SJEKKENE_OVERSKRIFT].append(Linje(tekst=setning, brikke=(_BOKSTAV[form.navn], form.navn, fortegn)))
        elif form.navn == RETNINGEN:
            retning = RETNINGSVISNING[_RETNING[form.verdier[0]]]
            deler[RETNINGEN_OVERSKRIFT].append(Linje(tekst=setning, retning=retning))
        elif form.navn == SISTE_20:
            treff = _SISTE_20.fullmatch(setning)
            retningene = _retningene(treff[2]) if treff else None
            if retningene is None:
                return None
            deler[SISTE_20_OVERSKRIFT].append(Linje(tekst=treff[1], retninger=retningene, slutt="."))
        elif form.navn == SISTE_MAANED:
            deler[SISTE_MAANED_OVERSKRIFT].append(Linje(tekst=setning))
        elif form.navn in (HOVEDINDEKSEN, SISTE_5):
            deler[HOVEDINDEKSEN_OVERSKRIFT].append(Linje(tekst=setning))
        else:
            return None
    # Gjennomgangen av 8.38 (ECH5): bare merket, eller ingen deler, gir teksten som før.
    fylte = tuple(Del(navn, tuple(linjer)) for navn, linjer in deler.items() if linjer)
    return Oppsett(fylte, merket=merket) if fylte else None
