"""Story 9.30: historien om designen kan finnes fra README-en.

Spesifikasjonen: _bmad-output/implementation-artifacts/
spec-9-30-historien-om-designen.md. Testene leser bare dokumentene.
"""

import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
PA = ROT / "_bmad-output/planning-artifacts"
DESIGNEN = ROT / "docs/designen.md"
RAADET = "«rådet» er KI-assistenten i Claude-appen"


def _les(sti: Path) -> str:
    return sti.read_text(encoding="utf-8")


def _linjene() -> list[str]:
    """De daterte linjene i docs/designen.md, under «Fra forslag til app»."""
    del_ = _les(DESIGNEN).split("\n## Fra forslag til app\n", 1)[1].split("\n## ", 1)[0]
    return [linje for linje in del_.splitlines() if linje.startswith("- **")]


def test_designen_har_fem_eller_seks_daterte_linjer_i_rekkefoelge():
    """Ville feilet hvis docs/designen.md manglet, hadde færre enn fem eller
    flere enn seks linjer, en linje uten dato, eller linjene ikke sto i
    rekkefølge."""
    linjene = _linjene()
    assert 5 <= len(linjene) <= 6, linjene
    datoene = [re.match(r"- \*\*(\d\d)\.(\d\d)\.2026:\*\* ", linje) for linje in linjene]
    assert all(datoene), linjene
    rekkefoelge = [(m.group(2), m.group(1)) for m in datoene]
    assert rekkefoelge == sorted(rekkefoelge), rekkefoelge


def test_hver_linje_lenker_til_en_fil_som_finnes():
    """Ville feilet hvis en linje ikke viste til fila der det står, eller
    lenken pekte på noe som ikke finnes."""
    for linje in _linjene():
        lenkene = re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", linje)
        assert lenkene, linje
        for lenke in lenkene:
            assert (DESIGNEN.parent / lenke).resolve().exists(), lenke


def test_designen_har_frontmatter_og_sier_hvor_tavla_ligger():
    """Ville feilet hvis fila manglet frontmatteren fra regel 4, eller ikke sa
    at tavla ligger i Claude og ikke i repoet."""
    tekst = _les(DESIGNEN)
    for felt in ("title: ", "status: ", "created: 2026-12-03", "updated: "):
        assert f"\n{felt}" in tekst.split("\n---\n", 1)[0], felt
    assert "ligger i Claude og ikke i repoet" in " ".join(tekst.split())
    assert RAADET in tekst


def test_readme_viser_til_designen_under_til_faglaerer():
    """Ville feilet hvis underpunktet «Designen» manglet under «Prosessen og
    KI-bruken» i «Til faglærer», eller «Dokumentene» ikke lenket til fila.

    Story 9.35 (gruppens svar 14.12 kl. 00:21 og samlet1 kl. 01:23): «Til faglærer»
    er tatt ut, og setningen om KI-assistenten står i linja om designen i
    «Dokumentene». Ville feilet hvis setningen manglet der, eller linja ikke
    lenket til fila.

    Gruppens mal 14.12 kl. 02:00 (`ec26817d`) går foran: «Dokumentene» har lenken i
    linja «Plan og krav», uten setningen. Ville feilet hvis lenken manglet, sto to
    ganger eller sto i en annen linje."""
    readme = _les(ROT / "README.md")
    assert "Til faglærer:" not in readme
    dokumentene = readme.split("\n## Dokumentene\n", 1)[1].split("\n## ", 1)[0]
    linjene = [linje for linje in dokumentene.splitlines() if "](docs/designen.md)" in linje]
    assert len(linjene) == 1, linjene
    # Gruppens mal 14.12 kl. 02:00 (`ec26817d`), som går foran tilleggene: lenken står i linja
    # «Plan og krav», uten setningen om KI-assistenten (åpent punkt i spesifikasjonen 9.35,
    # «Testene som er endret»).
    assert linjene[0].startswith("**Plan og krav:** "), linjene[0]
    assert linjene[0].count(" · [historien om designen](docs/designen.md) · ") == 1, linjene[0]


def test_raadet_er_forklart_der_ordet_brukes_om_designen():
    """Ville feilet hvis designreglene eller et av de to utdragene fra tavla
    brukte «rådet» uten å si at det er KI-assistenten."""
    for navn in ("designregler.md", "designutdrag-2026-10-13.md", "designutdrag-2026-11-08.md"):
        assert RAADET in _les(PA / navn), navn


def test_matrisen_sier_hvem_som_foreslo_og_hvem_som_valgte():
    """Ville feilet hvis raden «Design og brukeropplevelse» i den nyeste
    statusen ikke sa hvem som foreslo og hvem som valgte, med lenke til
    historien."""
    matrisen = _les(ROT / "docs/vurderingsmatrise.md")
    radene = [linje for linje in matrisen.splitlines() if linje.startswith("| **Design og brukeropplevelse**")]
    assert radene, "raden mangler"
    assert "](designen.md)" in radene[0] and "KI-assistenten" in radene[0] and "gruppen valgte" in radene[0]


def test_kommentaren_om_kommandoene_gjelder_etter_9_29():
    """Ville feilet hvis kommentaren i tests/test_docker.py fortsatt sa at
    README-en ikke har kommandoer."""
    kilden = _les(ROT / "tests/test_docker.py")
    assert "kommandoene staar i docs/installasjon.md, og README-en har ingen" not in kilden
    assert "Story 9.29" in kilden.split("def _kommandoene()", 1)[1].split('"""', 2)[1]
