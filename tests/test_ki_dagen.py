"""Story 10.6: KI-teksten om dagen på forsiden - FR-601, FR-603, FR-604,
FR-605, FR-607, NFR-02, NFR-06, AD-8, AD-10.

Spesifikasjonen er spec-10-6-ki-teksten-om-dagen-paa-forsiden.md. Testene
bruker en falsk modell (AD-8), og ingen test kaller Ollama eller EODHD.
"""

import ast
import copy
import functools
import hashlib
import importlib
import inspect
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import pytest

import app as app_modul
import ki_dagen
import lagring_sqlite
from dagsgrunnlag import dagsgrunnlag
from hjelpetekster import hjelpetekster
from ki_dagen import DAGSPROMPTVERSJON, REGLER_DAGEN, kontroller_dagen, lag_dagsprompt, lag_dagsrad
from ki_modell import ModellFeilet, Modellsvar
from ki_visning import DAGEN_AV, DAGEN_UTEN, DAGEN_UTEN_MODELL, KAPSEL, PERIODEN_UTEN, bygg_dagsvisning
from kilogg import Emne, KIRad
from kursdata import Aksje, Kursrad
from lagring_sqlite import SqliteKILogg, aapne_base
from test_app import HENTET, skriv_serie, skriv_vurdering
from test_ki_tekst import TIRSDAG, FalskModell, kjoer
from test_ki_visning import skriv_kirad
from vurderingsdata import Grunn, Vurdering

# Fredag 30.10.2026, en boersdag, og torsdagen foer.
FREDAG = date(2026, 10, 30)
TORSDAG = date(2026, 10, 29)


def vurdering(styrke: int, retning: str) -> Vurdering:
    trend, bevegelse, interesse = {
        (0, "Ingen"): (0, 0, 0),
        (1, "Positiv"): (1, 0, 0),
        (2, "Positiv"): (1, 1, 0),
        (2, "Negativ"): (-1, -1, 0),
        (2, "Blandet"): (1, -1, 0),
        (3, "Positiv"): (1, 1, 1),
    }[(styrke, retning)]
    return Vurdering(
        styrke=styrke,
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


def to_dager(foer: float, etter: float) -> list[Kursrad]:
    return [
        Kursrad(dato=TORSDAG, slutt=foer, justert_slutt=foer, volum=1000),
        Kursrad(dato=FREDAG, slutt=etter, justert_slutt=etter, volum=1000),
    ]


LISTA = (
    Aksje("AAA", "AAA.OL", "A", "Energi"),
    Aksje("BBB", "BBB.OL", "B", "Energi"),
    Aksje("CCC", "CCC.OL", "C", "Finans"),
    Aksje("DDD", "DDD.OL", "D", "Sjømat"),
)
SERIER = {
    "AAA": to_dager(100, 103),
    "BBB": to_dager(100, 98),
    "CCC": to_dager(100, 101),
    "DDD": to_dager(100, 100.4),
}
INDEKS = to_dager(1000, 1005)
VURDERINGER = {
    "AAA": vurdering(3, "Positiv"),
    "BBB": vurdering(2, "Negativ"),
    "CCC": vurdering(1, "Positiv"),
    "DDD": Grunn.SYMBOL_FEILET,
}


def grunnlaget(**endret):
    felt = dict(dag=FREDAG, lista=LISTA, vurderinger=VURDERINGER, serier=SERIER, indeksserie=INDEKS)
    felt.update(endret)
    return dagsgrunnlag(**felt)


class TestGrunnlaget:
    """Del A."""

    def test_feltene(self):
        """Ville feilet hvis grunnlaget talte feil: hovedindeksen steg 0,5,
        AAA og CCC gjorde det bedre, AAA og BBB skilte seg ut (styrke 2 og 3),
        og bare Energi har to aksjer med endring. Story 10.10: navnene, A
        med 3 av 3 foerst, og Energi med snittet 0,5 som bransjen som steg
        mest; ingen bransje falt."""
        assert dict(grunnlaget()) == {
            "aksjer": 4,
            "ukedag": "fredag",
            "hovedindeksen": "steg",
            "bedre_enn_indeksen": 2,
            "med_kurs": 4,
            "skilte_seg_ut": 2,
            "skilte_seg_ut_positiv": 1,
            "skilte_seg_ut_negativ": 1,
            "skilte_seg_ut_blandet": 0,
            "skilte_seg_ut_navn": [
                {"navn": "A", "styrke": 3, "retning": "positiv"},
                {"navn": "B", "styrke": 2, "retning": "negativ"},
            ],
            "bransjer": {"Energi": {"steg": 1, "med_endring": 2}},
            "bransje_mest_opp": "Energi",
        }

    def test_bare_heltall_og_tekst(self):
        """Ville feilet hvis grunnlaget fikk et desimaltall, en prosent eller
        en kurs (beslutningen 04.10, FR-607 rettet 05.10)."""

        def verdier(verdi):
            if isinstance(verdi, dict) or hasattr(verdi, "items"):
                for v in verdi.values():
                    yield from verdier(v)
            elif isinstance(verdi, (list, tuple)):
                # Story 10.10: navnene er en liste.
                for v in verdi:
                    yield from verdier(v)
            else:
                yield verdi

        for verdi in verdier(grunnlaget()):
            assert type(verdi) in (int, str)

    @pytest.mark.parametrize("antall", [3, 18])
    def test_antallet_er_lista_som_er_aktiv(self, antall):
        """Tillegget 08.10: ville feilet hvis grunnlaget sa 15 når lista hadde
        et annet antall. Prøver en liste med færre enn 15 og en med 18."""
        lista = tuple(Aksje(f"X{i}", f"X{i}.OL", f"X{i}", "Energi") for i in range(antall))
        vurderinger = {a.symbol: vurdering(1, "Positiv") for a in lista}
        serier = {a.symbol: to_dager(100, 101) for a in lista}
        g = dagsgrunnlag(FREDAG, lista, vurderinger, serier, INDEKS)
        assert g["aksjer"] == antall and g["med_kurs"] == antall

    def test_uten_indeks_er_hovedindeksen_ikke_med(self):
        """Ville feilet hvis grunnlaget sa noe om hovedindeksen uten den."""
        g = grunnlaget(indeksserie=None)
        assert "hovedindeksen" not in g and "bedre_enn_indeksen" not in g and "med_kurs" not in g

    def test_uten_vurdering_er_det_ikke_noe_grunnlag(self):
        """Ville feilet hvis det ble en tekst om en dag ingen aksje er vurdert."""
        assert grunnlaget(vurderinger={"DDD": Grunn.SYMBOL_FEILET}) is None


GRUNNLAG = {
    "aksjer": 15,
    "ukedag": "tirsdag",
    "hovedindeksen": "falt",
    "bedre_enn_indeksen": 9,
    "med_kurs": 15,
    "skilte_seg_ut": 4,
    "skilte_seg_ut_positiv": 2,
    "skilte_seg_ut_negativ": 1,
    "skilte_seg_ut_blandet": 1,
    "bransjer": {"Energi": {"steg": 1, "med_endring": 4}, "Sjømat": {"steg": 2, "med_endring": 2}},
}
GOD = (
    "Hovedindeksen falt tirsdag. 9 av 15 aksjer gjorde det bedre enn indeksen. 4 skilte seg ut: 2 med "
    "positiv retning, 1 negativ og 1 blandet. I energi steg 1 av 4 aksjer."
)


class TestKontrollen:
    """Del C, FR-603 med alle fire punktene."""

    def test_en_god_tekst_bestaar(self):
        """Eksempelteksten i utdraget §3. Ville feilet hvis kontrollen stoppet
        formene i prompten."""
        assert kontroller_dagen(GOD, GRUNNLAG).besto

    def test_tallene_staar_med_sifre(self):
        """Gjennomgangen (ECH10, VG7): tallene i formene står med sifre, så
        hvert tall som vises, har prikket strek. Ville feilet hvis «to av to»
        besto, som før gjennomgangen."""
        assert kontroller_dagen("I sjømat steg 2 av 2 aksjer.", GRUNNLAG).besto
        assert not kontroller_dagen("I sjømat steg to av to aksjer.", GRUNNLAG).besto

    @pytest.mark.parametrize(
        "tekst",
        [
            "Hovedindeksen falt ikke tirsdag.",
            "Hovedindeksen falt kraftig tirsdag.",
            "Aksjene gikk opp tirsdag.",
            "Oslo Børs gikk ned tirsdag.",
            "OSEBX gikk ned.",
            "Det var en negativ dag.",
            "Det var en urolig dag med store bevegelser.",
            "Equinor var vinneren.",
            "Finans gikk godt.",
            "Energiaksjene gikk opp.",
            "I energi steg 1 av 4 aksjer, så hele bransjen gikk ned.",
            "Hovedindeksen falt tirsdag for andre dag på rad.",
            "Flertallet av aksjene gjorde det godt.",
            "Tiden er inne for å handle.",
        ],
    )
    def test_bare_formene_og_bindeord(self, tekst):
        """Gjennomgangen (BH1-BH3, ECH2-ECH6, VG1, VG2): ville feilet hvis en
        nektelse, et synonym, et selskap, en bransje utenfor formen eller et
        ord om hvor kraftig noe var, besto. Resten av teksten kan bare være
        «og», «men» og tegnsetting."""
        svar = kontroller_dagen(tekst, GRUNNLAG)
        assert not svar.besto and any(g.startswith("1:") for g in svar.grunner), svar.grunner

    def test_formene_med_bindeord_bestaar(self):
        assert kontroller_dagen(
            "Hovedindeksen falt tirsdag, men 9 av de 15 aksjene gikk bedre enn indeksen.", GRUNNLAG
        ).besto
        en = {**GRUNNLAG, "skilte_seg_ut": 1, "skilte_seg_ut_positiv": 1, "skilte_seg_ut_negativ": 0}
        assert kontroller_dagen(
            "1 aksje skilte seg ut: 1 med positiv retning.", {**en, "skilte_seg_ut_blandet": 0}
        ).besto

    @pytest.mark.parametrize(
        "tekst",
        [
            "10 av 15 aksjer gjorde det bedre enn indeksen.",
            "5 skilte seg ut.",
            "4 skilte seg ut: 3 med positiv retning.",
            "I energi steg 2 av 4 aksjer.",
            "I sjømat steg tre av to aksjer.",
        ],
    )
    def test_et_tall_som_ikke_stemmer_ved_feltet_stoppes(self, tekst):
        """Punkt 2. Ville feilet hvis teksten kunne nevne et tall som ikke
        står i grunnlaget (kontrollpunktet i storyen)."""
        svar = kontroller_dagen(tekst, GRUNNLAG)
        assert not svar.besto and any(g.startswith("2:") for g in svar.grunner)

    @pytest.mark.parametrize(
        "tekst",
        ["Det var 15 aksjer i lista.", "Fem aksjer falt.", "Indeksen falt 1,2 %.", "Omsetningen var 300 millioner."],
    )
    def test_et_tall_utenfor_formene_stoppes(self, tekst):
        """Punkt 2: ville feilet hvis et tall utenfor formene besto, også et
        som står i grunnlaget (15). Gjennomgangen (BH10): grunnen er tallet."""
        svar = kontroller_dagen(tekst, GRUNNLAG)
        assert not svar.besto and any(g.startswith("2:") for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize(
        "tekst",
        ["Hovedindeksen steg tirsdag.", "Hovedindeksen var uendret tirsdag.", "Markedet var svakt.", "Børsen steg."],
    )
    def test_retningen_paa_hovedindeksen(self, tekst):
        """Punkt 1: ville feilet hvis teksten kunne si en annen retning enn
        grunnlaget, eller si noe om børsen utenfor formene."""
        svar = kontroller_dagen(tekst, GRUNNLAG)
        assert not svar.besto and any(g.startswith("1:") for g in svar.grunner)

    def test_hovedindeksen_uten_feltet_stoppes(self):
        uten = {k: v for k, v in GRUNNLAG.items() if k != "hovedindeksen"}
        assert not kontroller_dagen("Hovedindeksen falt tirsdag.", uten).besto

    @pytest.mark.parametrize(
        "tekst", ["Hovedindeksen falt onsdag.", "Hovedindeksen falt i dag.", "I går var det rolig."]
    )
    def test_ukedagen_og_i_dag(self, tekst):
        """Spørsmål 4: ville feilet hvis teksten fikk en annen ukedag, eller
        «i dag», som er feil når teksten leses senere."""
        assert not kontroller_dagen(tekst, GRUNNLAG).besto

    def test_en_bransje_som_ikke_er_i_grunnlaget_stoppes(self):
        """Spørsmål 3: ville feilet hvis teksten kunne nevne en bransje
        grunnlaget ikke har, eller bransjen utenfor formen."""
        assert not kontroller_dagen("I finans steg 1 av 2 aksjer.", GRUNNLAG).besto
        assert not kontroller_dagen("Energi hadde en god dag.", GRUNNLAG).besto

    @pytest.mark.parametrize("tekst", ["Det kan være lurt å kjøpe energiaksjer.", "Du bør holde aksjene."])
    def test_raad_stoppes(self, tekst):
        """Punkt 3, NFR-06: ville feilet hvis teksten kunne leses som et råd
        (kontrollpunktet i storyen)."""
        svar = kontroller_dagen(tekst, GRUNNLAG)
        assert not svar.besto and any(g.startswith("3:") for g in svar.grunner)

    @pytest.mark.parametrize(
        "tekst",
        ["Dette skyldes trolig oljeprisen.", "Det tyder på en sterk uke.", "Dette pleier å gjenta seg."],
    )
    def test_gjetning_stoppes(self, tekst):
        """Punkt 4: ville feilet hvis teksten kunne gjette på årsaker eller
        finne mønstre selv."""
        svar = kontroller_dagen(tekst, GRUNNLAG)
        assert not svar.besto and any(g.startswith("4:") for g in svar.grunner)

    def test_feltnavn_stoppes(self):
        assert not kontroller_dagen("skilte_seg_ut er ‹skilte_seg_ut›.", GRUNNLAG).besto

    def test_ingen_skilte_seg_ut(self):
        """Ville feilet hvis «Ingen aksjer skilte seg ut» besto når noen gjorde det."""
        assert not kontroller_dagen("Ingen aksjer skilte seg ut.", GRUNNLAG).besto
        null = {**GRUNNLAG, "skilte_seg_ut": 0, "skilte_seg_ut_positiv": 0, "skilte_seg_ut_negativ": 0}
        assert kontroller_dagen("Ingen aksjer skilte seg ut.", {**null, "skilte_seg_ut_blandet": 0}).besto


# Avtrykket av prompten for dagen (FR-605). Endres prompten, faar den ny
# versjon, og avtrykket settes paa nytt.
AVTRYKK = {
    "dag-1": "186958066d33e1588a31a6a6fa7dc5ca38bf6b8e31ad5242b008bf677c1472f7",
    # Story 10.10. Teksten til dag-1 staar i src/ki_dagen.py paa 059dc10c.
    # Tillegget kl. 17:21: tre nye former, og versjonen staar som dag-2, fordi den ikke er
    # flettet. Var f0377e8f....
    "dag-2": "cf1e7f7577f9f3afa07d1b7ca0db65845d9daecf9ef6cbf4ab472a6a33340c7a",
    # Story 10.11: formene med «mest» sier «av bransjene med minst to aksjer».
    "dag-3": "fd1f011d0d433374d1f28c16cbcbf0f225f07ea331d3165af6381ecad166bc7f",
    # Story 4.4: setningene om uka, antallet mot vanlig og bransjene ferdige
    # under opplysningene. Teksten til dag-3 staar i src/ki_dagen.py paa
    # df7842b3. Demoteksten for dagen er laget med dag-3.
    # Gruppens prøve 19.12 (svaret kl. 16:45): merkelappene bare for setningene
    # som står under opplysningene. Versjonen står som dag-4, fordi main og
    # kveldsjobben har dag-3. Var 0f1d68a7....
    "dag-4": "440144af5e5e0f370af8e62838c0ad44340d0a568207686e565ff02017f6984c",
    # Gruppens svar 20.12 kl. 18:55 (a og c): de ferdige setningene står i
    # reglene uten merkelapp, etter prøve 2. Teksten til dag-4 står i
    # src/ki_dagen.py på dc0a1c28.
    # Rettet 2026-12-21 (story 8.54, ECH2 i gjennomgangen av 4.4): reglene() tar
    # ut linjene før setningene settes inn. Koden er endret, prompten er den
    # samme (PROMPTENE i test_smaa_rettinger_8_54.py), så versjonen står som
    # dag-5. Var 54c169be....
    # Rettet 2026-12-21 (story 8.54, BL3 i gjennomgangen av 8.54, gruppens svar
    # kl. 17:51): «kan staa» i docstringen til reglene(). Prompten er den samme,
    # så versjonen står. Var 2a5b5513....
    "dag-5": "e1cd27e5690c0cb654a702f524cde054c10f102ebeeba9eb12598cfc995cac40",
    # Story 4.5 (gruppens svar 23.12 kl. 13:10, 13:18 og 13:48): setningene om
    # dem som skilte seg ut, hovedindeksen og «bedre enn indeksen» står ferdige,
    # og regelen om ‹ › står bare med BRANSJEFORMEN. Teksten til dag-5 står i
    # src/ki_dagen.py på 46b65544.
    # Rettet 2026-12-23 (BL1 og AK6 i gjennomgangen, gruppens svar kl. 21:36):
    # _RETNINGENE er med, og docstringene i ki_dagen.py er rettet. Prompten er den
    # samme, så versjonen står. Var d35520d4….
    "dag-6": "a67060b015908fa6571be10a6e3535e39b90ea26151d9a1bbb573047d9575dee",
}


def promptens_avtrykk() -> str:
    tekst = REGLER_DAGEN + inspect.getsource(lag_dagsprompt) + inspect.getsource(ki_dagen._vanlig)
    # Story 10.10: setningen om navnene.
    tekst += ki_dagen.SETNINGEN_NAVN + inspect.getsource(ki_dagen.setning_om_navnene)
    # Svaret 11.11 kl. 19:30: formen for én bransje og reglene() som velger den.
    tekst += ki_dagen.BRANSJEFORMEN + inspect.getsource(ki_dagen.reglene)
    # Story 4.4 (dag-4): de fire setningene appen gir ferdige, og funksjonene.
    # Rettet 2026-12-20 (dag-5, gruppens svar kl. 18:55): plassene i reglene der
    # setningene står uten merkelapp, i stedet for linjene med merkelappen.
    tekst += (
        repr(ki_dagen._MOT_ORD)
        + ki_dagen.AV_BRANSJENE
        + inspect.getsource(ki_dagen.setning_om_uka)
        + inspect.getsource(ki_dagen.setning_om_vanlig)
        + inspect.getsource(ki_dagen.setning_om_mest_opp)
        + inspect.getsource(ki_dagen.setning_om_mest_ned)
        # Gruppens prøve 19.12: det reglene() tar ut for setninger som mangler.
        + "".join(plass + "".join(felter) for plass, _lag, felter in ki_dagen._MED_SETNING)
        + ki_dagen._NAVNEREGELEN
    )
    # Story 4.5 (dag-6): setningene om dem som skilte seg ut, hovedindeksen og
    # «bedre enn indeksen», som appen gir ferdige.
    tekst += (
        inspect.getsource(ki_dagen.setning_om_skilte)
        + inspect.getsource(ki_dagen.setning_om_indeksen)
        + inspect.getsource(ki_dagen.setning_om_bedre)
    )
    # Gruppens svar 23.12 kl. 13:48: regelen om ‹ › bare med BRANSJEFORMEN.
    tekst += ki_dagen.INNSETTINGEN + ki_dagen.UTEN_INNSETTING
    # BL1 i gjennomgangen av 4.5 (gruppens svar 23.12 kl. 21:36): ordene og
    # rekkefølgen for retningene, som _MOT_ORD for setning_om_vanlig.
    tekst += repr(ki_dagen._RETNINGENE)
    return hashlib.sha256(tekst.replace("\r\n", "\n").encode("utf-8")).hexdigest()


# Story 4.5 (E3, gruppens svar 23.12 kl. 13:18): promptversjonen gjelder
# prompten og kontrollen sammen. Avtrykket av kontrollen regnes av koden, ikke
# av teksten i fila: funksjonen og alt den bruker på modulnivå, også i modulene
# i src den importerer fra, skrevet ut med ast.unparse uten kommentarer og
# docstringer. En ny kommentar gir da ikke ny versjon, men et nytt mønster, en
# ny liste eller en ny regel gjør det.
_SRC = Path(ki_dagen.__file__).resolve().parent


def _uten_docstring(node: ast.AST) -> ast.AST:
    node = copy.deepcopy(node)
    for n in ast.walk(node):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.body:
            foerste = n.body[0]
            if isinstance(foerste, ast.Expr) and isinstance(foerste.value, ast.Constant):
                if isinstance(foerste.value.value, str):
                    n.body = n.body[1:] or [ast.Pass()]
    return node


@functools.cache
def _definisjonene(modulnavn: str) -> tuple[dict[str, list[ast.AST]], dict[str, tuple[str, str]]]:
    """Navnene på modulnivå med setningene som gir dem en verdi, og navnene
    som er importert fra en annen modul i src."""
    modul = importlib.import_module(modulnavn)
    tre = ast.parse(Path(modul.__file__).read_text(encoding="utf-8"))
    defs: dict[str, list[ast.AST]] = {}
    importert: dict[str, tuple[str, str]] = {}
    for node in tre.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            defs.setdefault(node.name, []).append(node)
        elif isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            maal = node.targets if isinstance(node, ast.Assign) else [node.target]
            for m in maal:
                for n in ast.walk(m):
                    if isinstance(n, ast.Name):
                        defs.setdefault(n.id, []).append(node)
        elif isinstance(node, ast.ImportFrom) and node.module and (_SRC / f"{node.module}.py").exists():
            for alias in node.names:
                importert[alias.asname or alias.name] = (node.module, alias.name)
    return defs, importert


def kontrollens_deler(modulnavn: str, navn: str) -> list[str]:
    """Koden bak navn: definisjonen og alt den bruker, i fast rekkefølge."""
    deler: list[str] = []
    sett: set[tuple[str, str]] = set()

    def ta_med(modul: str, n: str) -> None:
        if (modul, n) in sett:
            return
        sett.add((modul, n))
        defs, importert = _definisjonene(modul)
        if n in importert:
            ta_med(*importert[n])
            return
        for node in defs.get(n, ()):
            tekst = f"{modul}: {ast.unparse(_uten_docstring(node))}"
            if tekst not in deler:
                deler.append(tekst)
            for brukt in sorted({x.id for x in ast.walk(node) if isinstance(x, ast.Name)}):
                ta_med(modul, brukt)

    ta_med(modulnavn, navn)
    return deler


def kontrollens_avtrykk(modulnavn: str = "ki_dagen", navn: str = "kontroller_dagen") -> str:
    return hashlib.sha256("\n".join(kontrollens_deler(modulnavn, navn)).encode("utf-8")).hexdigest()


# Story 4.5 (E3, AK22): avtrykket av kontrollen for dagen per promptversjon.
# Endres kontrollen, får prompten ny versjon, og et nytt avtrykk settes inn
# her. dag-5 har ikke noe avtrykk, fordi den hadde to kontroller: uten
# «0 ‹retning›» før 22.12, og med den fra 22.12 (1ca41a82, story 8.54 b).
KONTROLLAVTRYKK = {
    "dag-6": "5a6b030ed265b55f87dc77ec799debed358894a84952071e42f011fd5d410aa3",
}

# Story 8.56 (TH5 i gjennomgangen av 4.5, gruppens svar 27.12 kl. 12:15):
# kontrollens_avtrykk bruker ast.unparse, som kan skrive koden ulikt i en annen
# Python-versjon. Verdiene er regnet med 3.13, som CI og Docker bruker, så
# testene som sammenligner med dem, hoppes over med en annen versjon.
AVTRYKKETS_PYTHON = (3, 13)
SAMME_PYTHON = sys.version_info[:2] == AVTRYKKETS_PYTHON
bare_avtrykkets_python = pytest.mark.skipif(
    not SAMME_PYTHON, reason="KONTROLLAVTRYKK er regnet med ast.unparse i Python 3.13 (TH5 i gjennomgangen av 4.5)"
)

# Story 8.56 (TH6 i gjennomgangen av 4.5, gruppens svar 27.12 kl. 12:15): de
# låste verdiene. En endret kontroll skal få en ny versjon og en ny nøkkel i
# KONTROLLAVTRYKK, ikke en ny verdi for en versjon som alt er brukt (E3).
LAASTE_KONTROLLAVTRYKK = {
    "dag-6": "5a6b030ed265b55f87dc77ec799debed358894a84952071e42f011fd5d410aa3",
}


class TestLaasteKontrollavtrykk:
    def test_en_brukt_versjon_faar_ikke_ny_verdi(self):
        """TH6: ville feilet hvis verdien for dag-6 ble byttet ut i
        KONTROLLAVTRYKK i stedet for at kontrollen fikk en ny versjon."""
        for versjon, verdi in LAASTE_KONTROLLAVTRYKK.items():
            assert KONTROLLAVTRYKK.get(versjon) == verdi, (
                f"KONTROLLAVTRYKK[{versjon!r}] er endret. En endret kontroll får en ny versjon (E3)."
            )


class TestPrompten:
    """Del B, FR-605."""

    def test_versjonen_foelger_teksten(self):
        """Ville feilet hvis prompten fikk en annen tekst uten ny versjon. Da
        ser to prompter ut som én i loggen."""
        assert promptens_avtrykk() == AVTRYKK[DAGSPROMPTVERSJON]

    def test_versjonen_er_ikke_den_for_en_aksje(self):
        """Spørsmål 6: ville feilet hvis teksten om dagen og teksten om én
        aksje kunne få samme versjon i loggen."""
        from ki_prompt import PROMPTVERSJON

        assert DAGSPROMPTVERSJON != PROMPTVERSJON and DAGSPROMPTVERSJON.startswith("dag-")

    def test_prompten_har_grunnlaget_og_ingen_kurs(self):
        prompt = lag_dagsprompt(GRUNNLAG)
        assert json.dumps(GRUNNLAG, ensure_ascii=False, sort_keys=True) in prompt
        assert "Ikke gi råd" in prompt and "Ikke gjett på årsaker" in prompt


class EnModell(FalskModell):
    def __init__(self, tekst=GOD, feil=None):
        super().__init__(tekst, feil)
        self.prompter = []

    def lag_tekst(self, prompt):
        self.prompter.append(prompt)
        return super().lag_tekst(prompt)


class TestRaden:
    """Del D, FR-604 og FR-605."""

    def test_raden_har_versjonen_og_grunnlaget(self):
        rad = lag_dagsrad(Emne.dagen(date(2026, 11, 3)), GRUNNLAG, EnModell())
        assert rad.besto and rad.promptversjon == DAGSPROMPTVERSJON and rad.emne.slag == "dag"
        assert dict(rad.grunnlag)["skilte_seg_ut"] == 4

    def test_modellen_feilet_gir_en_rad_uten_tekst(self):
        """NFR-04: ville feilet hvis en feil hos modellen stoppet hentingen."""
        rad = lag_dagsrad(Emne.dagen(date(2026, 11, 3)), GRUNNLAG, EnModell(feil=ModellFeilet("tidsavbrudd")))
        assert rad.modellen_feilet and not rad.besto and "tidsavbrudd" in rad.grunn

    def test_en_tekst_som_ikke_bestaar_lagres_med_grunnen(self):
        rad = lag_dagsrad(Emne.dagen(date(2026, 11, 3)), GRUNNLAG, EnModell(tekst="Kjøp energi."))
        assert not rad.besto and rad.tekst == "Kjøp energi." and "3: «Kjøp»" in rad.grunn

    def test_bare_emnet_dag(self):
        with pytest.raises(ValueError):
            lag_dagsrad(Emne.aksje("EQNR", date(2026, 11, 3)), GRUNNLAG, EnModell())


def dagens_rad(base, dato=TIRSDAG):
    tilkobling = aapne_base(base)
    try:
        return SqliteKILogg(tilkobling, lambda: datetime(2026, 9, 22, 20, 0).astimezone()).les(Emne.dagen(dato))
    finally:
        tilkobling.close()


class _Teller(FalskModell):
    """Tekstene for aksjene, og eksempelteksten for dagen."""

    def __init__(self, feil_for_aksjene=None):
        super().__init__()
        self.dagkall = 0
        self.feil_for_aksjene = feil_for_aksjene

    def lag_tekst(self, prompt):
        # Svaret 11.11 kl. 19:30: reglene har formen for én bransje bare uten «mest».
        # Rettet 2026-12-19 (gruppens prøve): reglene() tar ut linjer for setninger
        # som mangler, så prompten kjennes på første linje.
        if prompt.startswith(REGLER_DAGEN.split("\n", 1)[0]):
            self.dagkall += 1
            self.kall += 1
            return Modellsvar(tekst="Hovedindeksen steg tirsdag.", modell="gemma4:e4b")
        if self.feil_for_aksjene is not None:
            self.kall += 1
            raise self.feil_for_aksjene
        return super().lag_tekst(prompt)


@pytest.fixture
def stier(tmp_path):
    """Som i test_ki_tekst.py: raamappa og testbasen i tmp_path (regel 22)."""
    return tmp_path / "raa", tmp_path / "db" / "ose.db"


class TestHentingen:
    """Del D, NFR-02: ett kall per børsdag, i hentingen."""

    def test_ett_kall_for_dagen_og_raden_staar(self, stier):
        """Ville feilet hvis modellen ble kalt to ganger for samme dag, eller
        raden ble laget på nytt samme kveld (FR-604)."""
        raa, base = stier
        modell = _Teller()
        kode, _, ut = kjoer(raa, base, modell)
        assert kode == 0 and modell.dagkall == 1
        rad = dagens_rad(base)
        assert rad is not None and rad.promptversjon == DAGSPROMPTVERSJON
        assert "Teksten om dagen: besto kontrollen." in ut
        andre = _Teller()
        kjoer(raa, base, andre)
        assert andre.dagkall == 0 and dagens_rad(base) == rad

    def test_feilet_modellen_for_en_aksje_kalles_den_ikke_for_dagen(self, stier):
        """Ville feilet hvis hentingen ventet på en modell som alt har feilet."""
        raa, base = stier
        modell = _Teller(feil_for_aksjene=ModellFeilet("tidsavbrudd"))
        kjoer(raa, base, modell)
        rad = dagens_rad(base)
        assert modell.dagkall == 0 and rad.modellen_feilet and "ikke kalt" in rad.grunn

    def test_ingen_rader_naar_modellen_ikke_er_klar(self, stier):
        """Svar c kl. 23:32: ville feilet hvis teksten om dagen ble skrevet når
        Ollama ikke svarer."""
        raa, base = stier

        class IkkeKlar(_Teller):
            def sjekk(self):
                return "Ollama svarer ikke"

        modell = IkkeKlar()
        kjoer(raa, base, modell)
        assert modell.kall == 0 and dagens_rad(base) is None

    def test_siden_kaller_aldri_modellen(self):
        """AD-10: ville feilet hvis webserveren importerte ki_dagen."""
        kilde = inspect.getsource(app_modul)
        assert "import ki_dagen" not in kilde and "from ki_dagen" not in kilde


# --- Forsiden (del E) -------------------------------------------------------


@pytest.fixture(autouse=True)
def fast_klokke(monkeypatch):
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 12, 31, 12, 0).astimezone())


@pytest.fixture
def klient():
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def forsiden_med(tekst: str | None, grunnlag=None, besto=True):
    """To aksjer med kurs og vurdering fredag 30.10, og raden for dagen."""
    rader = [
        Kursrad(dato=TORSDAG - timedelta(days=1), slutt=99.0, justert_slutt=99.0, volum=1000),
        *to_dager(100, 103),
    ]
    skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET), vurdert=False)
    skriv_vurdering("EQNR", FREDAG, vurdering(3, "Positiv"))
    skriv_serie("DNB", [*rader[:1], *to_dager(100, 98)], datetime.fromisoformat(HENTET), vurdert=False)
    skriv_vurdering("DNB", FREDAG, vurdering(1, "Positiv"))
    if grunnlag is None:
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            from app import SqliteOversiktsleser

            poster = SqliteOversiktsleser(tilkobling).oversikt()
            lista = tuple(p.aksje for p in poster)
            serier = {a.symbol: lagring_sqlite.SqliteKurslager(tilkobling).serie(a.symbol) for a in lista}
            vurderinger = {a.symbol: SqliteOversiktsleser(tilkobling).vurdering(a.symbol, FREDAG) for a in lista}
            grunnlag = dagsgrunnlag(FREDAG, lista, vurderinger, serier, None)
        finally:
            tilkobling.close()
    if tekst is not None:
        skriv_kirad(
            KIRad(
                emne=Emne.dagen(FREDAG),
                grunnlag=grunnlag,
                regelen="r",
                tekst=tekst,
                besto=besto,
                grunn=None if besto else "2: tallet",
                promptversjon=DAGSPROMPTVERSJON,
                tjeneste="lokal",
                modell="gemma4:e4b",
            )
        )
    return grunnlag


TEKSTEN = "1 skilte seg ut: 1 med positiv retning."


def html(klient, adresse="/", kapsel=None) -> str:
    if kapsel is not None:
        klient.set_cookie(KAPSEL, kapsel)
    svar = klient.get(adresse)
    assert svar.status_code == 200
    return svar.data.decode("utf-8")


class TestForsiden:
    def test_teksten_vises_med_merket_modellen_og_prikkede_tall(self, klient):
        """Utdraget §3. Ville feilet hvis teksten ikke sto under tabellen,
        eller tallene ikke hadde prikket strek (spørsmål 8)."""
        forsiden_med(TEKSTEN)
        side = html(klient)
        assert "Børsdagen kort fortalt" in side and "Laget av KI" in side
        assert '<span class="tall">1</span> skilte seg ut' in side
        # Story 9.25 (E4): «Modell: …, …», som på aksjesiden (FR-602).
        assert "Modell: gemma4:e4b, lokal" in side
        # Story 8.26 (tillegg 20): stegene i omvisningen står i data-steg øverst.
        side = re.sub(r' data-steg="[^"]*"', "", side)
        assert side.index('class="tabell') < side.index("boersdagen-kort-fortalt")

    def test_grunnlaget_maa_stemme_med_siden(self, klient):
        """FR-607: ville feilet hvis teksten ble vist når grunnlaget ikke
        stemmer med det siden viser."""
        grunnlag = forsiden_med(None)
        forsiden_med(TEKSTEN, grunnlag={**grunnlag, "skilte_seg_ut": 2, "skilte_seg_ut_positiv": 2})
        side = html(klient)
        # Story 8.49 (gruppens svar 14.12 kl. 01:50 og 02:05): siden sier grunnen.
        assert TEKSTEN not in side and "det modellen fikk, er ikke det samme som siden viser nå" in side

    def test_en_tekst_som_ikke_besto_vises_ikke(self, klient):
        forsiden_med(TEKSTEN, besto=False)
        side = html(klient)
        # Story 8.49: siden sier at kontrollen stoppet teksten.
        assert TEKSTEN not in side and "KI-teksten for denne dagen ble stoppet av kontrollen" in side
        # Story 3.7 (tillegg 1, spørsmål 8): en tekst kontrollen stoppet, har en
        # rad, og er ikke en dag uten modell. Ville feilet hvis siden blandet dem.
        assert DAGEN_UTEN_MODELL not in side and "Slik slår du den på" not in side

    def test_uten_rad(self, klient):
        forsiden_med(None)
        side = html(klient)
        # Story 3.7 (tillegg 1): i den ekte versjonen sier linja når teksten
        # lages, med lenken til installasjonen. Ville feilet uten linja eller lenken.
        assert (
            f'<p class="uten">{DAGEN_UTEN_MODELL} <a href="https://github.com/IBE160-2026/G74-lund-osen/blob/main/'
            'docs/installasjon.md#ki-teksten">Slik slår du den på</a></p>'
        ) in side

    def test_uten_rad_med_modellen_klar(self, klient, monkeypatch):
        """Story 9.34 (gruppens svar 09.12 kl. 21:08, steg 2): med merket fra
        startskriptet sier linja at modellen er klar og at teksten kommer ved
        neste henting, uten lenken. Ville feilet hvis lenken sto igjen."""
        from pathlib import Path

        import lagring_sqlite

        # Story 9.34 (gjennomgangen, BL6): KI er på, som etter vinduet.
        monkeypatch.setenv("OSE_KI_TJENESTE", "lokal")
        # T1 (gruppens svar 10.12 kl. 11:40): fredag kveld, før midnatt.
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 30, 23, 0).astimezone())
        merket = Path(lagring_sqlite.BASE_STI).parent.parent / "ki-modell-klar"
        merket.parent.mkdir(parents=True, exist_ok=True)
        merket.write_text("klar\n", encoding="utf-8")
        forsiden_med(None)
        side = html(klient)
        assert (
            '<p class="uten">Dagen er uten KI-tekst ennå. '
            "Språkmodellen er klar, og teksten kommer ved neste henting.</p>"
        ) in side
        assert "Slik slår du den på" not in side and DAGEN_UTEN_MODELL not in side

    @pytest.mark.parametrize(
        "naa",
        [datetime(2026, 11, 1, 12, 0), datetime(2026, 11, 2, 12, 0), datetime(2026, 12, 31, 12, 0)],
        ids=["soendag etter fredagen", "mandag paa dagtid", "31.12"],
    )
    def test_merket_naar_dagen_ikke_er_innevaerende(self, klient, monkeypatch, naa):
        """Gruppens svar 10.12 kl. 11:40 (T1 i gjennomgangen av 9.34): søndag
        er fredagen fortsatt inneværende børsdag, og teksten kan komme. Fra
        mandag kan den ikke det (AD-7), og linja sier at teksten lages fra
        neste henting, ikke for denne dagen. Ville feilet med samme linje for
        alle tre."""
        from pathlib import Path

        import lagring_sqlite

        monkeypatch.setenv("OSE_KI_TJENESTE", "lokal")
        monkeypatch.setattr(app_modul, "naa", lambda: naa.astimezone())
        merket = Path(lagring_sqlite.BASE_STI).parent.parent / "ki-modell-klar"
        merket.parent.mkdir(parents=True, exist_ok=True)
        merket.write_text("klar\n", encoding="utf-8")
        forsiden_med(None)
        side = html(klient)
        senere = (
            '<p class="uten">Dagen er uten KI-tekst. Språkmodellen er klar. '
            "KI-teksten lages fra neste henting etter kl. 22, ikke for denne dagen.</p>"
        )
        if naa.day == 1:
            assert "teksten kommer ved neste henting" in side and senere not in side
        else:
            assert senere in side and "teksten kommer ved neste henting" not in side

    @pytest.mark.parametrize("tilfelle", ["eldre dag", "andre aksjer har tekst"])
    def test_merket_endrer_ikke_de_andre_tilfellene(self, klient, monkeypatch, tilfelle):
        """Story 9.34 (gjennomgangen, TH3): med merket og KI på står linja
        som før for en eldre dag og når aksjene har KI-tekst den dagen. Ville
        feilet hvis merket ble sjekket før de to."""
        from pathlib import Path

        import lagring_sqlite
        from test_ki_visning import kirad

        monkeypatch.setenv("OSE_KI_TJENESTE", "lokal")
        merket = Path(lagring_sqlite.BASE_STI).parent.parent / "ki-modell-klar"
        merket.parent.mkdir(parents=True, exist_ok=True)
        merket.write_text("klar\n", encoding="utf-8")
        forsiden_med(None)
        if tilfelle == "eldre dag":
            side = html(klient, f"/?periode=velg&dag={TORSDAG.isoformat()}")
        else:
            skriv_kirad(kirad(FREDAG))
            side = html(klient)
        assert DAGEN_UTEN in side and "Språkmodellen er klar" not in side

    def test_merket_teller_ikke_naar_ki_er_av(self, klient):
        """Story 9.34 (gjennomgangen, BL6): med OSE_KI_TJENESTE=av, som
        testene har, står linja med lenken selv om merket finnes."""
        from pathlib import Path

        import lagring_sqlite

        merket = Path(lagring_sqlite.BASE_STI).parent.parent / "ki-modell-klar"
        merket.parent.mkdir(parents=True, exist_ok=True)
        merket.write_text("klar\n", encoding="utf-8")
        forsiden_med(None)
        side = html(klient)
        assert DAGEN_UTEN_MODELL in side and "Språkmodellen er klar" not in side

    def test_uten_dagstekst_men_med_tekster_for_aksjene_staar_ikke_linja(self, klient):
        """Story 3.7 (gjennomgangen, ECH5). Ville feilet hvis forsiden sa at
        maskinen trenger en modell når aksjene har KI-tekst den dagen."""
        from test_ki_visning import kirad

        forsiden_med(None)
        skriv_kirad(kirad(FREDAG))
        side = html(klient)
        assert DAGEN_UTEN in side and DAGEN_UTEN_MODELL not in side and "Slik slår du den på" not in side

    def test_bryteren_slaar_av_begge_ki_tekstene(self, klient):
        """FR-601: ville feilet hvis bryteren ikke slo av teksten om dagen,
        eller ikke var den samme kapselen som på aksjesiden."""
        forsiden_med(TEKSTEN)
        side = html(klient, kapsel="av")
        assert TEKSTEN not in side and DAGEN_AV in side
        assert 'name="til" value="paa"' in side and 'aria-checked="false"' in side

    def test_bryteren_sender_tilbake_til_delen(self, klient):
        svar = klient.post("/ki", data={"til": "av", "tilbake": "/"})
        assert svar.status_code == 303 and svar.headers["Location"].endswith("/#boersdagen-kort-fortalt")
        assert "ose_ki=av" in svar.headers["Set-Cookie"]

    def test_en_periode_har_ingen_tekst(self, klient):
        """Spørsmål 1: ville feilet hvis en periode viste teksten for én dag."""
        forsiden_med(TEKSTEN)
        side = html(klient, "/?periode=1-uke")
        assert PERIODEN_UTEN in side and TEKSTEN not in side

    def test_min_liste_har_ikke_delen(self, klient):
        """Spørsmål 9: FR-607 gjelder markedsoversikten."""
        forsiden_med(TEKSTEN)
        # Story 8.26 (tillegg 20): stegene i omvisningen står i data-steg på alle sidene.
        assert "Børsdagen kort fortalt" not in re.sub(r' data-steg="[^"]*"', "", html(klient, "/min-liste?vis=alle"))

    def test_linja_om_min_liste_under_teksten(self, klient):
        """Story 10.10, spørsmål 10 (gjennomgangen, VG1): ville feilet hvis
        forsiden ikke viste linja appen skriver om Min liste under teksten,
        viste den uten merkede aksjer, eller viste den med KI av."""
        import re

        forsiden_med(TEKSTEN)
        assert "min-liste-linje" not in html(klient)
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            lagring_sqlite.SqliteMinlistelager(tilkobling).merk("EQNR")
        finally:
            tilkobling.close()
        side = html(klient)
        # Story 8.38 (AK35): linja med lista og merkene, eller som før.
        # Rettet 2026-12-20 (story 8.53): setningen først, «Denne aksjen i Min
        # liste skilte seg ut:». Var «I Min liste skilte … seg ut.».
        linja = re.search(
            r'<p class="min-liste-linje">Denne aksjen i Min liste skilte seg ut: [^<]+ \(3 av 3, positiv\)\. '
            r'<span class="merke-app">Skrevet av appen\.</span></p>'
            r'|<div class="min-liste-linje"><span>Denne aksjen i Min liste skilte seg ut:</span><ul class="ki-aksjene">.*?'
            r'<span class="merke-app">Skrevet av appen\.</span></div>',
            side,
        )
        assert linja and side.index('class="ki-tekst"') < linja.start(), side[side.index("boersdagen-kort-fortalt") :][
            :1500
        ]
        assert "min-liste-linje" not in html(klient, kapsel="av")

    def test_s14_teksten_om_dagen_staar_som_oppsett(self, klient):
        """Gruppens svar på S14 (TH4 c, 10.12 kl. 00:05): en lagret tekst om
        dagen i fast form står som KI-oppsett på oversikten i den ekte
        versjonen (AK33). Ville feilet hvis dagens_oppsett ga None der."""
        forsiden_med(TEKSTEN)
        side = html(klient)
        assert '<div class="ki-oppsett">' in side

    def test_hentingen_og_forsiden_regner_det_samme_grunnlaget(self, klient):
        """Story 10.10, tillegget (gjennomgangen, VG2, FR-607): med 12 vurderte
        dager før har grunnlaget fra hentingen antallet mot vanlig, og
        forsiden viser teksten. Ville feilet hvis hentingen eller forsiden
        leste de tidligere vurderingene ulikt, så teksten forsvant."""
        from dagsgrunnlag import VANLIG, dagene_foer
        from ki_tekst import _grunnlaget_for_dagen
        from lagring_sqlite import SqliteVurderingslager

        forsiden_med(None)
        for d in dagene_foer(FREDAG, 12):
            skriv_vurdering("EQNR", d, vurdering(2, "Positiv"))
            skriv_vurdering("DNB", d, vurdering(1, "Positiv"))
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            from app import SqliteOversiktsleser

            lista = tuple(p.aksje for p in SqliteOversiktsleser(tilkobling).oversikt())
        finally:
            tilkobling.close()
        # Hentingen venter til hver aksje i lista har en rad for dagen.
        for a in lista:
            if a.symbol not in ("EQNR", "DNB"):
                skriv_vurdering(a.symbol, FREDAG, Grunn.SYMBOL_FEILET)
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            klokke = app_modul.naa
            grunnlag, grunn = _grunnlaget_for_dagen(
                tilkobling,
                SqliteKILogg(tilkobling, klokke),
                SqliteVurderingslager(tilkobling, klokke, lista),
                FREDAG,
                lista,
                lambda: FREDAG,
                lambda _: None,
            )
        finally:
            tilkobling.close()
        assert grunnlag is not None, grunn
        assert grunnlag[VANLIG] == 1
        forsiden_med(TEKSTEN, grunnlag=dict(grunnlag))
        side = html(klient)
        # Story 8.38 (AK33): som avsnitt eller som oppsett.
        assert 'class="ki-tekst"' in side and DAGEN_UTEN not in side

    def test_vakta_stopper_et_raad(self):
        """NFR-06: ville feilet hvis en tekst som besto kontrollen, men sier
        «kjøp», ble vist."""
        rad = KIRad(
            emne=Emne.dagen(FREDAG),
            grunnlag=GRUNNLAG,
            regelen="r",
            tekst="Kjøp nå.",
            besto=True,
            grunn=None,
            promptversjon=DAGSPROMPTVERSJON,
            tjeneste="lokal",
            modell="m",
        )
        assert not bygg_dagsvisning(rad, GRUNNLAG).vist


class TestHjelpen:
    """Del F, regel 19."""

    def test_hjelpen_har_ordene_fra_utdraget_i_tre_setninger(self):
        tekst = hjelpetekster()["boersdagen_kort_fortalt"].tekst
        # Story 8.26 (tillegg 18): høyst tre setninger og 50 ord; begynnelsen står som før.
        assert tekst.startswith("Et kort sammendrag av børsdagen, skrevet av en språkmodell (KI).")
        assert "tall med prikket strek står i det modellen fikk, og den gir ikke råd." in tekst

    def test_docs_hjelp_og_readme_sier_det_samme(self):
        """Regel 19: ville feilet hvis hjelpen på siden og docs/hjelp.md eller
        README-en sa ulikt om hva modellen fikk."""
        from pathlib import Path

        rot = Path(__file__).resolve().parent.parent
        hjelp = (rot / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert "### Hva er «Børsdagen kort fortalt» på forsiden?" in hjelp
        assert "Dagen er uten KI-tekst." in hjelp
        # Gjennomgangen (BH6, VG6): setningen om hva modellen fikk, ordrett i begge.
        tekst = hjelpetekster()["boersdagen_kort_fortalt"].tekst
        # Story 10.10: «bare det appen regnet ut», fordi modellen ogsaa faar navnene.
        setningen = tekst[
            tekst.index("Modellen fikk bare det appen regnet ut:") : tekst.index("nyheter.") + len("nyheter.")
        ]
        assert setningen in hjelp
        assert "Børsdagen kort fortalt" in (rot / "README.md").read_text(encoding="utf-8")


class TestDemoen:
    """Del G: teksten om dagen i demoen, laget med Gemma."""

    def test_demoteksten_er_laget_med_prompten_som_staar(self):
        """Ville feilet hvis prompten ble endret uten at demoteksten ble laget
        på nytt (uv run python src/demo_ki.py --dagen)."""
        import demo
        from demo_ki import dagens_promptavtrykk, les_dagsraden

        # Rettet 2026-12-18 (story 4.4): demoteksten er laget med dag-3 og staar,
        # saa den leses med avtrykket for dag-3, ikke prompten slik den er naa.
        rad = les_dagsraden(prompt=AVTRYKK["dag-3"])
        assert dagens_promptavtrykk() == AVTRYKK[DAGSPROMPTVERSJON]
        assert rad.emne.dato == demo.SLUTTDATO and rad.promptversjon == "dag-3"
        assert rad.besto and kontroller_dagen(rad.tekst, rad.grunnlag).besto

    def test_forsiden_i_demoen_viser_teksten(self, monkeypatch):
        """Ville feilet hvis grunnlaget i demoteksten ikke stemte med det
        forsiden i demoen viser, eller demoen ikke skrev raden inn."""
        import shutil
        import tempfile
        from pathlib import Path

        import demo
        from demo_ki import les_dagsraden
        from lagring_sqlite import demo_sti

        with tempfile.TemporaryDirectory() as mappe:
            mal = Path(mappe) / "demo.db"
            demo.lag_demobase(mal, skriv=lambda _: None)
            sti = demo_sti()
            sti.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(mal, sti)
        monkeypatch.setenv(app_modul.I_DEMO, "1")
        monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0).astimezone())
        side = app_modul.app.test_client().get("/").data.decode("utf-8")
        tekst = les_dagsraden().tekst
        # Story 10.10 (svaret 11.11 kl. 16:05): Gemma i demoen.
        # Story 9.25 (E4): «Modell: …, …», som på aksjesiden (FR-602).
        # Story 8.35 (gruppens svar 07.12 kl. 01:25 og 08:45): teksten om
        # dagen i demoen er skrevet for hånd for de 18 aksjene, og merket
        # sier det i stedet for «Laget av KI» og linja med modellen.
        from ki_visning import MERKE_FOR_HAAND, prikkede_tall

        delen = side.split('id="boersdagen-kort-fortalt"', 1)[1].split("</section>", 1)[0]
        assert MERKE_FOR_HAAND in delen and "Modell:" not in delen and "Laget av KI" not in delen

        # Story 8.38 (AK33): teksten i demoen følger formene, så den står som oppsett.
        from ki_i_testene import viser_teksten

        assert viser_teksten(side, tekst) and DAGEN_UTEN not in side
        _ = prikkede_tall


class TestEtterGjennomgangen:
    """Funnene fra gjennomgangen av 10.6 som gjelder hentingen og bryteren."""

    def test_ikke_teksten_om_dagen_foer_alle_aksjene_har_en_rad(self, stier):
        """BH4, ECH1, VG3: ville feilet hvis teksten om dagen ble laget når en
        aksje ennå mangler raden for dagen, for da står raden med et grunnlag
        siden aldri regner, og dagen blir for godt uten tekst."""
        from ki_tekst import lag_ki_tekster
        from test_ki_tekst import OEYEBLIKK

        raa, base = stier
        kjoer(raa, base, None)
        tilkobling = aapne_base(base)
        try:
            tilkobling.execute("DELETE FROM vurdering WHERE symbol = 'EQNR' AND dato = ?", (TIRSDAG.isoformat(),))
            tilkobling.commit()
        except Exception:
            pytest.skip("vurdering kan ikke slettes i denne basen")
        finally:
            tilkobling.close()
        modell = _Teller()
        linjer = []
        lag_ki_tekster(base, TIRSDAG, lambda: OEYEBLIKK, modell, linjer.append, med_dagen=True)
        assert modell.dagkall == 0 and dagens_rad(base) is None
        assert "Teksten om dagen: venter til alle aksjene har en rad for dagen." in linjer[-1]

    def test_velg_dag_viser_teksten_for_den_dagen(self, klient):
        """VG4: ville feilet hvis en valgt dag viste teksten for siste dag,
        eller ingen tekst, eller bryteren ikke sendte tilbake til dagen."""
        forsiden_med(TEKSTEN)
        skriv_vurdering("EQNR", TORSDAG, vurdering(2, "Negativ"))
        skriv_vurdering("DNB", TORSDAG, vurdering(1, "Positiv"))
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            from app import SqliteOversiktsleser

            leser = SqliteOversiktsleser(tilkobling)
            lista = tuple(p.aksje for p in leser.oversikt())
            serier = {a.symbol: lagring_sqlite.SqliteKurslager(tilkobling).serie(a.symbol) for a in lista}
            grunnlag = dagsgrunnlag(
                TORSDAG, lista, {a.symbol: leser.vurdering(a.symbol, TORSDAG) for a in lista}, serier, None
            )
        finally:
            tilkobling.close()
        torsdag = "1 skilte seg ut: 1 med negativ retning."
        skriv_kirad(
            KIRad(
                emne=Emne.dagen(TORSDAG),
                grunnlag=grunnlag,
                regelen="r",
                tekst=torsdag,
                besto=True,
                grunn=None,
                promptversjon=DAGSPROMPTVERSJON,
                tjeneste="lokal",
                modell="gemma4:e4b",
            )
        )
        side = html(klient, f"/?periode=velg&dag={TORSDAG.isoformat()}")
        assert '<span class="tall">1</span> med negativ retning' in side and TEKSTEN not in side
        assert f'name="tilbake" value="/?periode=velg&amp;dag={TORSDAG.isoformat()}"' in side

    def test_bryteren_tilbake_til_valgt_dag(self, klient):
        svar = klient.post("/ki", data={"til": "av", "tilbake": f"/?periode=velg&dag={FREDAG.isoformat()}"})
        assert svar.headers["Location"].endswith(f"/?periode=velg&dag={FREDAG.isoformat()}#boersdagen-kort-fortalt")

    def test_bryteren_uten_tilbake_gaar_til_forsiden_som_foer(self, klient):
        """ECH12: ville feilet hvis en forespørsel uten tilbake fikk ankeret."""
        svar = klient.post("/ki", data={"til": "av"})
        assert svar.headers["Location"] in ("/", "http://localhost/")
