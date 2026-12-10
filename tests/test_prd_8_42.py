"""Story 8.42 (AK9, spørsmål 12, gruppens svar 10.12 kl. 20:05): PRD-en sier at
en dag valgt i datofeltet vises med en gang, og at «Vis dagen» står for
tastaturet og uten skript (FR-101 og FR-201, ikke FR-104), og FR-203 har
forklaringen over kalenderen, pilene og linja om grensen bakover. Endringen
har en datert linje under «Endringer etter 12.11». Dokumenttest (--dokumentene).
"""

import re
from pathlib import Path

ROT = Path(__file__).resolve().parents[1]
MAPPA = ROT / "_bmad-output" / "planning-artifacts" / "prds" / "prd-G74-lund-osen-2026-09-20"
PRD = MAPPA / "prd.md"
LOGGEN = MAPPA / "prd-endringslogg.md"


def _krav(navn: str) -> str:
    tekst = PRD.read_text(encoding="utf-8")
    start = tekst.index(f"#### {navn} ")
    slutt = tekst.find("\n#### ", start + 1)
    return " ".join(tekst[start:slutt].split())


def test_fr_101_og_fr_201():
    """Ville feilet med «datofeltet med «Vis dagen»» som eneste vei, som før."""
    for navn in ("FR-101", "FR-201"):
        krav = _krav(navn)
        assert "datofeltet med «Vis dagen»" not in krav, navn
        assert "vises med en gang" in krav and "«Vis dagen» står for tastaturet og uten skript" in krav, navn
    assert "også med «Vis dagen»" not in _krav("FR-101")


def test_fr_203():
    """Ville feilet uten forklaringen, pilene og linja i FR-203."""
    krav = _krav("FR-203")
    assert "forklaring av alle merkene" in krav
    assert "første måned med signal" in krav
    assert "Signalet regnes fra [første dag]. Kursene før brukes til snittet." in krav


def test_datert_linje():
    """Ville feilet uten en datert linje med kravenes ID under «Endringer etter 12.11»."""
    etter = LOGGEN.read_text(encoding="utf-8").split("## Endringer etter 12.11", 1)[1]
    assert re.search(r"^\*Endret 2026-12-1\d \(FR-101, FR-201 og FR-203, story 8\.42", etter, re.M)
