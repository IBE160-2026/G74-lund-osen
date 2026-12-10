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
    # Story 9.34 (gruppens svar 09.12 kl. 20:50): underpunktet «Med Docker» er
    # blitt avsnittet «Med Docker Desktop», som bare lenker til steg 1–4.
    blokka = _les(ROT / "README.md").split("Til faglærer:\n", 1)[1].split("\n\n![", 1)[0].strip("\n")
    avsnittene = blokka.split("\n\n")
    linjene = [a for a in avsnittene if a.startswith("**Med Docker Desktop:**")]
    assert len(linjene) == 1, avsnittene
    # Avsnittet står sist av de fire, før punktet om testene.
    i = avsnittene.index(linjene[0])
    assert avsnittene[i - 1].startswith("**Snarvei:**") and avsnittene[i + 1].startswith("- Testene"), avsnittene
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
    """Ville feilet hvis avsnittet «Med Docker Desktop» under «Til faglærer»
    manglet eller ikke lenket til steg 1–4, eller de to kommandoene for demoen
    ikke sto som en hel linje i en boks i docs/installasjon.md. Story 9.34:
    kommandoene står bare i installasjonen."""
    linja = _med_docker()
    # Gruppens svar 10.12 kl. 11:40 (spørsmål A): så demoen.
    assert linja == (
        "**Med Docker Desktop:** [steg 1–4](docs/installasjon.md#med-docker-desktop), så [demoen](docs/installasjon.md#demoen)."
    ), linja
    boksene = re.findall(r"(?ms)^```\n(.*?)\n```$", _les(ROT / "docs/installasjon.md"))
    for kommando in ("docker compose up --build demo", "docker compose --profile demo down"):
        assert kommando in boksene, kommando


def test_med_docker_sier_det_installasjonen_sier_om_noekkelen_og_grafikkortet():
    """Ville feilet hvis installasjonen ikke lenger sa det om nøkkelen og
    grafikkortet. Story 9.34: avsnittet «Den ekte versjonen» sier at den
    trenger en gratis nøkkel fra EODHD; grafikkortet står i installasjonen."""
    _med_docker()
    readme = _les(ROT / "README.md")
    assert "Første gang trenger den en gratis nøkkel fra EODHD." in readme
    installasjonen = _les(ROT / "docs/installasjon.md")
    assert "Lag en gratis bruker hos [EODHD]" in installasjonen
    assert "grafikkort fra NVIDIA" in installasjonen and "Uten det starter ikke Ollama i Docker" in installasjonen
    assert "Egen nøkkel til Gemini, Anthropic eller OpenAI" in installasjonen
