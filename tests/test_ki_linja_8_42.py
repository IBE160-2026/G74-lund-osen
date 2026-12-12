"""Story 8.42, tillegg E og spørsmål 31 (gruppens svar 11.12 kl. 20:20).

Linja over KI-teksten i «Signalet forklart» sier hvor regelforklaringen
står, og KI-delen om sjekkene har en annen overskrift enn «Sjekkene», som er
navnet på hjelpen bak «?» ved «Hvorfor signalet ble …». Prompten, KI-formene
og kontrollen endres ikke. Testene er skrevet før rettingen og feilet mot
koden fra før. Demoen lages fra en testbase under tmp_path (regel 22), og
ingen test gjør nettkall (AD-8) eller kjører en modell.
"""

from pathlib import Path

import ki_oppsett
from test_vis_meg_rundt_8_26 import _side, klient, mal  # noqa: F401

ROT = Path(__file__).resolve().parents[1]
LINJA = "Regelforklaringen er kortene under «Hvorfor signalet ble …» øverst på siden."
OVERSKRIFTEN = "Om sjekkene"


def _ki(side: str) -> str:
    return side.split('id="ki-teksten"', 1)[1].split("</section>", 1)[0]


def test_overskriften_i_oppsettet():
    """Ville feilet med «Sjekkene», samme navn som hjelpen for regelforklaringen."""
    assert ki_oppsett.SJEKKENE_OVERSKRIFT == OVERSKRIFTEN


def test_linja_laget_av_ki(klient):  # noqa: F811
    """Ville feilet med «Regelforklaringen over er det signalet bygger på.»."""
    ki = _ki(_side(klient, "/aksje/BRFE"))
    assert f'<p class="merke-ki">Laget av KI. {LINJA}</p>' in ki
    assert "Regelforklaringen over" not in ki
    assert f'<h3 class="ki-delnavn">{OVERSKRIFTEN}</h3>' in ki
    assert '<h3 class="ki-delnavn">Sjekkene</h3>' not in ki


def test_linja_skrevet_for_haand(klient):  # noqa: F811
    """Ville feilet med «over» i linja for en tekst skrevet for hånd i demoen."""
    from ki_visning import MERKE_FOR_HAAND

    ki = _ki(_side(klient, "/aksje/MTFJ"))
    assert f'<p class="merke-ki for-haand">{MERKE_FOR_HAAND} {LINJA}</p>' in ki
    assert "Regelforklaringen over" not in ki


def test_overskriften_paa_siden_finnes():
    """Linja peker på overskriften som står på siden."""
    malen = (ROT / "src" / "templates" / "aksje.html").read_text(encoding="utf-8")
    assert "<h2>Hvorfor signalet ble " in malen


def test_prompten_formene_og_kontrollen_er_urort():
    """Overskriften står bare i oppsettet for visningen, ikke i prompten, i
    formene eller i kontrollen."""
    for fil in ("ki_prompt.py", "ki_formene.py", "ki_kontroll.py"):
        tekst = (ROT / "src" / fil).read_text(encoding="utf-8")
        assert OVERSKRIFTEN not in tekst, fil
