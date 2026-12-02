"""Story 9.29: fem krav der dokumentene var uklare, og Docker i README-en.

Spesifikasjonen: _bmad-output/implementation-artifacts/
spec-9-29-uklare-krav-og-docker-i-readme.md. Testene leser bare dokumentene.
At statusen i sporingen følger tabellen i §2, og at testfilene i sporingen
finnes, holdes av tests/test_prd_sporing_9_20.py.
"""

import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
PRD_MAPPE = ROT / "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20"


def _les(sti: Path) -> str:
    return sti.read_text(encoding="utf-8")


def _kravet(fr: str) -> str:
    """Teksten under overskriften for kravet i prd.md, til neste overskrift."""
    etter = _les(PRD_MAPPE / "prd.md").split(f"\n#### {fr} — ", 1)[1]
    return re.split(r"(?m)^#{2,4} ", etter, maxsplit=1)[0]


def _raden(fr: str) -> list[str]:
    for rad in _les(PRD_MAPPE / "prd-sporing.md").splitlines():
        if rad.startswith(f"| {fr} |"):
            return [c.strip() for c in rad.strip().strip("|").split("|")]
    raise AssertionError(fr)


def _med_docker() -> str:
    lista = _les(ROT / "README.md").split("Til faglærer:\n", 1)[1].split("\n\n", 1)[0].splitlines()
    linjene = [linje for linje in lista if linje.startswith("  - Med Docker: ")]
    assert len(linjene) == 1, linjene
    # Underpunktet står under «Prøv appen», før punktet om testene.
    punktene = [linje for linje in lista if linje.startswith(("- ", "  - Med Docker: "))]
    i = punktene.index(linjene[0])
    assert punktene[i - 1].startswith("- Prøv appen") and punktene[i + 1].startswith("- Testene"), punktene
    return linjene[0]


def test_fr_108_sier_at_filteret_er_tatt_bort():
    """Ville feilet hvis FR-108 begynte rett på «Oversikten har ikke noe
    filter», uten å si at filteret er tatt bort, eller avsnittet under
    tabellen i §2 ikke sa hvorfor raden er «ekstra» og «nei»."""
    assert _kravet("FR-108").split("\n\n", 1)[1].startswith("*Tatt bort etter gruppens ønske 11.11.2026")
    del2 = _les(PRD_MAPPE / "prd.md").split("### Kjerne, ekstra og senere\n", 1)[1].split("\n### ", 1)[0]
    etter_tabellen = " ".join(linje for linje in del2.splitlines() if not linje.startswith("|"))
    assert "Filteret på signalet (FR-108) var ekstra" in etter_tabellen
    assert "«ekstra» og «nei»" in etter_tabellen


def test_fr_408_sier_at_ki_tekst_for_smaa_hull_er_senere():
    """Ville feilet hvis raden «KI-tekst for små hull» sto som senere i §2
    uten at selve kravet sa det."""
    kravet = " ".join(_kravet("FR-408").split())
    assert "KI-tekst for små hull, 1–3 kvelder uten henting, er ikke i v1, men kan komme senere (§2, §8)." in kravet


def test_fr_414_har_testfila_og_staar_som_senere():
    """Ville feilet hvis sporingen sa «ingen» om testene for tabellen og
    kommandoen fra 2.14, eller ikke sa at visningen venter på FR-207."""
    _, _, status, storyene, testene = _raden("FR-414")
    assert status == "senere" and storyene == "2.14"
    assert "`tests/test_eksdato_2_14.py`" in testene and "FR-207" in testene
    assert "FR-414" in _les(ROT / "tests/test_eksdato_2_14.py")


def test_fr_204_og_fr_702_har_opphavet():
    """Ville feilet hvis et av de to kravene uten story bare sa «levert før
    nedbrytingen», uten merket og commiten, eller «Slik leses kolonnene» ikke
    forklarte merket."""
    for fr, dato in (("FR-204", "2026-09-21"), ("FR-702", "2026-09-20")):
        storyene = _raden(fr)[3]
        assert re.fullmatch(
            rf"levert før nedbrytingen `\[ADOPTED {dato}\]`, commit `[0-9a-f]{{7}}`( og `[0-9a-f]{{7}}`)?", storyene
        ), storyene
    kolonnene = _les(PRD_MAPPE / "prd-sporing.md").split("\n## Slik leses kolonnene\n", 1)[1].split("\n## ", 1)[0]
    assert "`[ADOPTED <dato>]`" in kolonnene and "ARCHITECTURE-SPINE.md" in kolonnene


def test_med_docker_har_kommandoene_fra_installasjonen():
    """Ville feilet hvis underpunktet «Med Docker» under «Til faglærer»
    manglet, hadde en kommando som ikke står som en hel linje i en boks i
    docs/installasjon.md, eller ikke hadde de to for demoen."""
    linja = _med_docker()
    kommandoene = re.findall(r"`(docker [^`]+)`", linja)
    assert kommandoene == ["docker compose up --build demo", "docker compose --profile demo down"], kommandoene
    boksene = re.findall(r"(?ms)^```\n(.*?)\n```$", _les(ROT / "docs/installasjon.md"))
    for kommando in kommandoene:
        assert kommando in boksene, kommando
    assert "http://127.0.0.1:8000" in linja


def test_med_docker_sier_det_installasjonen_sier_om_noekkelen_og_grafikkortet():
    """Ville feilet hvis setningen om den ekte versjonen manglet, eller
    installasjonen ikke lenger sa det samme."""
    linja = _med_docker()
    assert "gratis nøkkel fra EODHD" in linja
    assert "grafikkort fra NVIDIA eller en egen nøkkel" in linja
    installasjonen = _les(ROT / "docs/installasjon.md")
    assert "Lag en gratis bruker hos [EODHD]" in installasjonen
    assert "grafikkort fra NVIDIA" in installasjonen and "Uten det starter ikke Ollama i Docker" in installasjonen
    assert "Egen nøkkel til Gemini, Anthropic eller OpenAI" in installasjonen
