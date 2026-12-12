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


def test_spoersmaal_28_samme_ord_som_8_42():
    """Spørsmål 28 (gruppens svar 11.12 kl. 20:20): ville feilet med «Med
    «Vis dagen»» og «unntatt «Vis dagen»» i tekstene fra 8.39 i FR-106,
    FR-201 og docs/hjelp.md, når 8.42 sier «Med en dag valgt i datofeltet»."""
    fr106, fr201 = _krav("FR-106"), _krav("FR-201")
    assert "Med en dag valgt i datofeltet står grunnene for dagen" in fr106
    assert "Med «Vis dagen» står grunnene" not in fr106
    assert "unntatt med en dag valgt i datofeltet, der kortene øverst har dagen" in fr201
    assert "unntatt «Vis dagen»" not in fr201
    hjelpen = " ".join((ROT / "docs" / "hjelp.md").read_text(encoding="utf-8").split())
    assert "Med en dag valgt i datofeltet sier linja det samme for den dagen" in hjelpen
    assert "Med «Vis dagen» sier linja" not in hjelpen
    assert "men ikke med «Vis dagen», der kortene øverst har dagen" not in hjelpen
    etter = LOGGEN.read_text(encoding="utf-8").split("## Endringer etter 12.11", 1)[1]
    assert re.search(r"^\*Endret 2026-12-11 \(FR-106 og FR-201, story 8\.42, spørsmål 28", etter, re.M)


def test_fr_706_viser_teksten_kortene_har():
    """Gjennomgangen 11.12 (L18, BL7): ville feilet med «1,1 % standardavvik»
    og «× medianen» i eksempelet i FR-706, når kortene for sjekkene sier
    ordene fra ordlista (spørsmål 26). Eksempelet lages av de samme
    funksjonene som kortene, og endringen har en datert linje."""
    from signalberegning import STANDARD, _bevegelsesforklaring, _interesseforklaring

    krav = _krav("FR-706")
    # Dokumentet har vanlig mellomrom foran %, sidene hardt (regel 21).
    bevegelse = _bevegelsesforklaring(-0.035, 0.011).replace(" ", " ")
    interesse = _interesseforklaring(4.95, STANDARD).replace(" ", " ")
    assert f"Bevegelse -1 ({bevegelse})" in krav, krav
    assert f"Interesse -1 ({interesse})" in krav, krav
    assert "standardavvik)" not in krav and "× medianen" not in krav
    etter = LOGGEN.read_text(encoding="utf-8").split("## Endringer etter 12.11", 1)[1]
    assert re.search(r"^\*Endret 2026-12-12 \(FR-706, story 8\.42, spørsmål 25 og 26", etter, re.M)
