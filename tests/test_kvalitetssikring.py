"""Story 9.1: docs/kvalitetssikring.md følger repoet.

Hver spesifikasjon med status done har en egen rad i tabellen per story i §3
og i tabellen over gjennomgangene i §5, og hver test som kvalitetssikring.md
og vurderingsmatrise.md nevner med fil og navn, finnes. Det samme gjelder
testene vedlegget fra 17.10 nevner uten fil. Testene leser filene og kjører
ingenting.
"""

import ast
import functools
import re
from pathlib import Path

import pytest

ROT = Path(__file__).resolve().parent.parent
KVALITETSSIKRING = ROT / "docs" / "kvalitetssikring.md"
MATRISE = ROT / "docs" / "vurderingsmatrise.md"
SPESIFIKASJONER = ROT / "_bmad-output" / "implementation-artifacts"
TESTER = ROT / "tests"

# tests/test_x.py::Klasse::test_navn, tests/test_x.py::test_navn eller med
# nøstede klasser, og med en parameter i hakeparentes som skal bort.
TESTNAVN = re.compile(r"tests/((?:\w+/)*test_\w+\.py)::((?:\w+::)*\w+)(?:\[[^\]`]*\])?")

# Spesifikasjoner som deler story med en annen, og hva raden for dem begynner
# med i tabellene. Den andre har bare storynummeret. Gjennomgangen av 9.1
# (ECH3): uten dette kunne raden for en spesifikasjon dekke en annens.
EGEN_MERKELAPP = {
    "spec-2-3-hentingen-fra-kl-21": "2.3, kl. 21",
    "spec-2-3-hentingen-fra-kl-22": "2.3, kl. 22",
    "spec-3-4-alle-ti-kombinasjonene-paa-siste-demodag": "3.4, alle 10",
    # Gruppens svar 04.11 kl. 22:23, ved siden av spesifikasjonen for funnene i 8.2b.
    "spec-8-2b-som-designforslaget": "8.2b, designforslaget",
    # Gruppens svar 05.11 kl. 12:33 og 19:33, ved siden av spesifikasjonen for 2.3d.
    "spec-2-3d-tidlig-stopp-og-ci": "2.3d, tidlig stopp",
}

# Tester som har fått nytt navn etter at et dokument nevnte dem, med det nye
# navnet. En linje fjernes ikke (regel 13), så det gamle navnet godtas her.
# Vedlegget nevner testene uten fil, så der godtas det gamle navnet alene.
# Grensen gikk tilbake til kl. 22:00 fra 20.10 (gruppens svar 19.10 kl. 22:19).
OMDOEPT: dict[str, str] = {
    "tests/test_fetch_prices.py::TestTidskontrollen::test_grensen_er_kl_21": "tests/test_fetch_prices.py::TestTidskontrollen::test_grensen_er_kl_22",
    "tests/test_fetch_prices.py::TestTidskontrollen::test_kl_21_presis_henter": "tests/test_fetch_prices.py::TestTidskontrollen::test_kl_22_presis_henter",
    "tests/test_fetch_prices.py::TestTidskontrollen::test_boersdag_kl_20_59_59_gir_0_kall_og_nevner_flagget": (
        "tests/test_fetch_prices.py::TestTidskontrollen::test_boersdag_kl_21_59_59_gir_0_kall_og_nevner_flagget"
    ),
    "tests/test_fetch_prices.py::TestVintertid::test_kl_20_59_i_oslo_i_november_nekter": "tests/test_fetch_prices.py::TestVintertid::test_kl_21_59_i_oslo_i_november_nekter",
    # Story 8.47 (gruppens svar 13.12 kl. 21:55, 6bfa9e85): snarveien lages
    # uten spørsmål, så testene for ja og nei i 3.6 fikk nye navn.
    "tests/test_ikonet_og_snarveien_3_6.py::TestSnarveien::test_ja_lager_snarveien_med_ikonet": (
        "tests/test_ikonet_og_snarveien_3_6.py::TestSnarveien::test_snarveien_lages_med_ikonet_uten_spoersmaal"
    ),
    "tests/test_ikonet_og_snarveien_3_6.py::TestSnarveien::test_en_snarvei_til_en_annen_kopi_ja_flytter_den_hit": (
        "tests/test_ikonet_og_snarveien_3_6.py::TestSnarveien::test_en_snarvei_til_en_annen_kopi_starter_denne_kopien"
    ),
    "tests/test_ikonet_og_snarveien_3_6.py::TestSnarveien::test_en_snarvei_til_en_annen_kopi_nei_huskes_i_denne_kopien": (
        "tests/test_ikonet_og_snarveien_3_6.py::TestSnarveien::test_et_nei_til_aa_flytte_fra_foer_gjelder"
    ),
    "tests/test_ikonet_og_snarveien_3_6.py::TestSnarveien::test_et_nei_til_aa_flytte_stopper_ikke_tilbudet_naar_den_blir_doed": (
        "tests/test_ikonet_og_snarveien_3_6.py::TestSnarveien::test_et_nei_til_aa_flytte_stopper_ikke_snarveien_naar_den_blir_doed"
    ),
    # «Din egen liste» i begge versjonene (gruppens svar 14.12 kl. 15:10): den
    # ekte versjonen har ingen stegkort, så testen fra HE10 i 9.18 har fått nytt
    # navn. Vedlegget fra 17.10 nevner det gamle, som historikk.
    "tests/test_din_egen_liste_8_22.py::test_tre_stegkort_i_rekkefoelgen_fra_utdraget": (
        "tests/test_din_egen_liste_8_22.py::test_den_ekte_versjonen_har_ingen_stegkort"
    ),
    # Story 9.35 (gruppens svar 14.12 kl. 13:50 og 13:55): anbefalingen gjelder den ekte
    # versjonen, ikke demoen, så de to testene for anbefalingen har fått nye navn. Vedlegget
    # fra 17.10 nevner de gamle, som historikk.
    "tests/test_docker.py::TestReadmeDemoenAnbefales::test_kom_i_gang_anbefaler_demoen_for_faglaerer_og_sensor": (
        "tests/test_docker.py::TestReadmeDemoenAnbefales::test_kom_i_gang_anbefaler_den_ekte_versjonen"
    ),
    "tests/test_docker.py::TestReadmeBakPiler::test_pila_til_demoen_sier_at_den_er_anbefalt_for_faglaerer_og_sensor": (
        "tests/test_docker.py::TestReadmeBakPiler::test_pila_til_demoen_sier_at_den_er_uten_noekkel"
    ),
}

# Story 8.26 (gruppens ønske 11.11 kl. 17:48, tillegg 4): testene som ble
# tatt bort med filteret på signalet, og som vedlegget nevner fra 8.23.
# Story 8.37a: de to testene i tests/test_notater.py om kjøpet og salget ved et notat er tatt bort med
# tenkt kjøp og salg. Vedlegget fra 17.10 nevner dem fortsatt, som historikk.
TATT_BORT = {
    "test_ved_0_staar_2_av_3_med_lenke",
    "test_eksemplene_har_tall_og_ett_aapent_og_ett_avsluttet_kjoep",
    "test_knappen_ved_notatet_heter_som_i_spoersmaalet_med_salg",
    # Story 8.37c: testene for «Vis meg rundt» og den gamle omvisningen
    # (test_vis_meg_rundt_8_9.py, test_omvisningen_8_25.py og testene om de to
    # knappene) er tatt bort med dem. Den nye omvisningen prøves i
    # test_omvisningen_8_37c.py.
    "test_aksjesiden_uten_sjekker",
    "test_borte_naar_hjelpen_er_av",
    "test_foelg_en_aksje_er_folg_i_omvisningen",
    "test_hver_side_vet_hvilken_side_den_er",
    "test_knappen_og_stegene_peker_paa_noe_som_finnes",
    "test_teksten_og_steget_sier_at_av_ogsaa_skjuler_omvisningen",
    "test_tekstene_fra_tavla",
}

# Antall spesifikasjoner med status done da testen ble skrevet, 17.10: 41 før
# spesifikasjonen for 9.1 selv. Gulvet fanger en lesing av status som slutter
# å virke.
MINST_FERDIGE = 41


def _frontmatter(spesifikasjon: Path) -> dict[str, str]:
    """Nøkkel og verdi mellom de to første linjene med «---»."""
    linjer = spesifikasjon.read_text(encoding="utf-8").splitlines()
    if not linjer or linjer[0].strip() != "---":
        return {}
    felt = {}
    for linje in linjer[1:]:
        if linje.strip() == "---":
            break
        if ":" in linje:
            noekkel, verdi = linje.split(":", 1)
            felt[noekkel.strip()] = verdi.strip().strip("'\"")
    return felt


def _merkelapp(spesifikasjon: Path) -> str:
    """spec-2-3b-... gir 2.3b, spec-10-2a-... gir 10.2a."""
    treff = re.match(r"spec-(\d+)-(\d+[a-z0-9]*)(?:-|\.md$)", spesifikasjon.name)
    if not treff:
        pytest.fail(f"Navnet {spesifikasjon.name} gir ingen story. Ventet spec-<epic>-<story>-…")
    return f"{treff.group(1)}.{treff.group(2)}"


def alle() -> list[Path]:
    return sorted(SPESIFIKASJONER.glob("spec-*.md"))


def ferdige() -> list[Path]:
    return [s for s in alle() if _frontmatter(s).get("status") == "done"]


def _tabellen_under(tekst: str, overskrift: str, kolonne: str) -> list[str]:
    """Første celle i hver rad i den første tabellen etter overskriften,
    der første kolonne heter kolonne. Bare den tabellen, så en annen tabell
    med samme kolonne lenger ned ikke teller (gjennomgangen av 9.1, ECH2)."""
    if f"\n{overskrift}\n" not in tekst:
        pytest.fail(f"Overskriften «{overskrift}» finnes ikke i {KVALITETSSIKRING.name}")
    linjer = tekst.split(f"\n{overskrift}\n", 1)[1].splitlines()
    celler, i_tabell = [], False
    for linje in linjer:
        if not i_tabell:
            if linje.startswith(f"| {kolonne} |"):
                i_tabell = True
            elif linje.startswith("#"):
                break
            continue
        if not linje.startswith("|"):
            break
        if not linje.startswith("|---"):
            celler.append(linje.split("|")[1].strip())
    if not celler:
        pytest.fail(f"Ingen tabell med «{kolonne}» under «{overskrift}»")
    return celler


def _har_rad(celler: list[str], spesifikasjon: Path) -> bool:
    """Om en rad er spesifikasjonens egen. Raden for en med egen merkelapp
    begynner med den. Raden for den andre har storynummeret alene, fulgt av
    mellomrom eller komma, men ikke en av de egne merkelappene."""
    egen = EGEN_MERKELAPP.get(spesifikasjon.stem)
    if egen:
        return any(c.startswith(egen) for c in celler)
    merke = _merkelapp(spesifikasjon)
    andres = [m for m in EGEN_MERKELAPP.values() if m.split(",")[0] == merke]
    return any(
        (c == merke or c.startswith(merke + " ") or c.startswith(merke + ","))
        and not any(c.startswith(m) for m in andres)
        for c in celler
    )


def test_merkelappen_leses_av_filnavnet():
    assert _merkelapp(Path("spec-2-3b-kallene.md")) == "2.3b"
    assert _merkelapp(Path("spec-10-2a-modellen.md")) == "10.2a"
    assert _merkelapp(Path("spec-8-15-sortering.md")) == "8.15"


def test_status_leses_bare_fra_frontmatter(tmp_path):
    """Ville feilet hvis en linje «status: done» i teksten ble lest."""
    fil = tmp_path / "spec-1-1-x.md"
    fil.write_text("---\ntitle: x\nstatus: 'in-review'\n---\n\nstatus: done\n", encoding="utf-8")
    assert _frontmatter(fil)["status"] == "in-review"
    fil.write_text("status: done\n", encoding="utf-8")
    assert _frontmatter(fil) == {}


def test_det_finnes_ferdige_spesifikasjoner():
    """Ville feilet hvis lesingen av status sluttet å virke, så testene
    under ikke prøvde noe."""
    assert len(ferdige()) >= MINST_FERDIGE


def test_hver_story_som_deles_har_egen_merkelapp():
    """Deler to spesifikasjoner story, må alle utenom én ha en egen
    merkelapp. Ville feilet med en ny spesifikasjon for samme story uten."""
    per_merke: dict[str, list[str]] = {}
    for s in alle():
        per_merke.setdefault(_merkelapp(s), []).append(s.stem)
    for merke, stammer in per_merke.items():
        uten = [s for s in stammer if s not in EGEN_MERKELAPP]
        assert len(uten) <= 1, (merke, uten)


@pytest.mark.parametrize(
    "overskrift, kolonne",
    [
        ("### Per story", "Story"),
        ("### Gjennomgangen av hver story", "Story"),
    ],
)
def test_hver_ferdige_spesifikasjon_har_en_rad(overskrift, kolonne):
    """Ville feilet hvis raden for en spesifikasjon med status done ble tatt
    bort fra tabellen i §3 eller §5, eller en spesifikasjon ble satt til done
    uten rad. Raden må være dens egen, ikke en for en annen spesifikasjon med
    samme story (ECH3)."""
    celler = _tabellen_under(KVALITETSSIKRING.read_text(encoding="utf-8"), overskrift, kolonne)
    mangler = [s.stem for s in ferdige() if not _har_rad(celler, s)]
    assert not mangler, (overskrift, mangler)


@functools.lru_cache(maxsize=None)
def _testene_i_fila(fil: Path) -> frozenset[str]:
    """Hver test og klasse i fila, med klassene foran: «test», «Klasse»,
    «Klasse::test» og «Ytre::Indre::test». Også async def."""
    if not fil.is_file():
        return frozenset()
    navn = set()

    def gaa(noder, foran: str) -> None:
        for node in noder:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
                navn.add(foran + node.name)
            elif isinstance(node, ast.ClassDef):
                navn.add(foran + node.name)
                gaa(node.body, f"{foran}{node.name}::")

    gaa(ast.parse(fil.read_text(encoding="utf-8")).body, "")
    return frozenset(navn)


def _alle_testnavn() -> set[str]:
    """Navnet på hver test i tests/, uten fil og klasse."""
    navn = set()
    for fil in TESTER.rglob("test_*.py"):
        navn.update(n.rsplit("::", 1)[-1] for n in _testene_i_fila(fil))
    return navn


def test_lesingen_tar_med_async_noestede_klasser_og_en_fil_som_mangler(tmp_path):
    fil = tmp_path / "test_x.py"
    fil.write_text("class TestA:\n    class TestB:\n        async def test_c(self): pass\n", encoding="utf-8")
    assert {"TestA", "TestA::TestB", "TestA::TestB::test_c"} <= _testene_i_fila(fil)
    assert _testene_i_fila(tmp_path / "finnes_ikke.py") == frozenset()


@pytest.mark.parametrize("dokument", [KVALITETSSIKRING, MATRISE], ids=lambda d: d.name)
def test_hver_test_dokumentene_nevner_finnes(dokument):
    """Ville feilet hvis et testnavn i dokumentet var skrevet feil, eller testen
    var flyttet eller fikk nytt navn uten at dokumentet fulgte med. En fil
    som ikke finnes, står i lista, ikke som en feil midt i sjekken."""
    nevnt = TESTNAVN.findall(dokument.read_text(encoding="utf-8"))
    assert nevnt, dokument.name
    borte = sorted(
        {
            f"tests/{fil}::{navn}"
            for fil, navn in nevnt
            if navn not in _testene_i_fila(TESTER / fil) and f"tests/{fil}::{navn}" not in OMDOEPT
        }
    )
    assert not borte, borte


def test_testene_i_vedlegget_fra_17_10_finnes():
    """Gjennomgangen av 9.1 (BH3, BH4): vedlegget fra 17.10 nevner testene uten
    fil. Hvert navn finnes i tests/, utenom gamle navn merket «før 17.10:».
    Ville feilet med et navn som er skrevet feil i vedlegget."""
    tekst = KVALITETSSIKRING.read_text(encoding="utf-8")
    del_ = tekst.split("\n### Fra 2.2 til 10.3, én linje per spesifikasjon\n", 1)[1]
    gamle = set(re.findall(r"før 17\.10: `(?:\w+::)?(test_\w+)`", del_))
    omdoept = {gammel.rsplit("::", 1)[-1] for gammel in OMDOEPT}
    nevnt = set(re.findall(r"`(?:\w+::)*(test_\w+)", del_)) - gamle - omdoept - TATT_BORT
    assert nevnt
    borte = sorted(nevnt - _alle_testnavn())
    assert not borte, borte


def test_det_nye_navnet_finnes_for_hver_omdoepte_test():
    """Ville feilet hvis en test i OMDOEPT fikk nytt navn igjen, eller ble
    tatt bort, så det gamle navnet viste til ingenting."""
    borte = []
    for ny in OMDOEPT.values():
        fil, navn = ny.removeprefix("tests/").split("::", 1)
        if navn not in _testene_i_fila(TESTER / fil):
            borte.append(ny)
    assert not borte, borte
