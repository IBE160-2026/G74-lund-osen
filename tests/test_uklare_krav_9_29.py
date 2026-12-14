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
    # Story 9.35 (gruppens svar 14.12 kl. 00:21 og samlet1 kl. 01:23): «Til faglærer»
    # er tatt ut, og Docker står bak linja til installasjonen rett under «API-nøkler».
    linja = "**Docker, uv, Linux og hjelp når du står fast:** [Installasjonen](docs/installasjon.md)."
    readme = _les(ROT / "README.md")
    assert readme.count(linja) == 1, "linja til installasjonen mangler"
    kom_i_gang = readme.split("\n## Kom i gang: nedlasting og installasjon\n", 1)[1].split("\n## ", 1)[0]
    # Gruppens mal 14.12 kl. 02:00 (`ec26817d`): en strek under «Kom i gang», før «Status».
    assert kom_i_gang.rstrip("\n").removesuffix("\n\n---").endswith(linja), kom_i_gang[-200:]
    return linja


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
    # Story 9.35: lenken går til installasjonen, der «Med Docker Desktop» og demoen står.
    assert "](docs/installasjon.md)" in linja and "Docker" in linja, linja
    installasjonen = _les(ROT / "docs/installasjon.md")
    assert '<a name="med-docker-desktop"></a>' in installasjonen or "### Med Docker Desktop" in installasjonen
    boksene = re.findall(r"(?ms)^```\n(.*?)\n```$", _les(ROT / "docs/installasjon.md"))
    for kommando in ("docker compose up --build demo", "docker compose --profile demo down"):
        assert kommando in boksene, kommando


def test_med_docker_sier_det_installasjonen_sier_om_noekkelen_og_grafikkortet():
    """Ville feilet hvis installasjonen ikke lenger sa det om nøkkelen og
    grafikkortet. Story 9.34: avsnittet «Den ekte versjonen» sier at den
    trenger en gratis nøkkel fra EODHD; grafikkortet står i installasjonen."""
    _med_docker()
    readme = _les(ROT / "README.md")
    # Story 9.35: avsnittet «Den ekte versjonen» er tatt ut med «Til faglærer»; nøkkelen
    # står i raden «Trenger» i tabellen og i steg 1 i «Kom i gang». Svarene kl. 14:05–15:10
    # (`bcc2f20f`): den ekte versjonen i første kolonne, og nøkkelen i steg 4.
    assert (
        "| Trenger | En gratis nøkkel fra EODHD, og 9,5 GB ledig, eller 15,3 GB hvis Ollama ikke er installert "
        "fra før, for KI-teksten på Windows | Ingen konto og ingen nøkkel |"
    ) in readme
    assert "**4. Hent din gratis API-nøkkel**" in readme
    installasjonen = _les(ROT / "docs/installasjon.md")
    assert "Lag en gratis bruker hos [EODHD]" in installasjonen
    assert "grafikkort fra NVIDIA" in installasjonen and "Uten det starter ikke Ollama i Docker" in installasjonen
    assert "Egen nøkkel til Gemini, Anthropic eller OpenAI" in installasjonen
