"""U171 (gruppens svar 14.12 kl. 19:03–19:06, steg 3 b, og kl. 22:26):
linja om Min liste under «Børsdagen kort fortalt».

- Når Min liste er de samme aksjene som lista, står ikke linja, fordi den
  gjentar «Blant dem var». Er Min liste ulik, står den som før.
- «og 6 andre» og «seg ut.» står i samme punkt, ikke brutt over to linjer.

Rettet 2026-12-20 (story 8.53, gjennomgangen, ECH1): appen skriver ikke lenger
«I Min liste skilte … seg ut.», men setningen før lista og tom slutt
(test_de_18_mest_omsatte_8_53.py). test_og_andre_seg_ut_i_samme_punkt tester
mekanismen i malen, at slutt står i det siste punktet, ikke det appen skriver.
"""

from flask import render_template_string

import app as app_modul
import lagring_sqlite
from dagsgrunnlag import MIN_LISTE_EN, MIN_LISTE_FLERE
from ki_oppsett import Linje
from lagring_sqlite import aapne_base
from signalberegning import STANDARD
from test_ki_dagen import TEKSTEN, fast_klokke, forsiden_med, html, klient  # noqa: F401


def _merk(*symboler: str) -> None:
    t = aapne_base(lagring_sqlite.BASE_STI)
    try:
        lager = lagring_sqlite.SqliteMinlistelager(t)
        for s in symboler:
            lager.merk(s)
    finally:
        t.close()


def _lista() -> list[str]:
    t = aapne_base(lagring_sqlite.BASE_STI)
    try:
        return [s for (s,) in t.execute("SELECT symbol FROM aksje WHERE ut IS NULL ORDER BY rowid")]
    finally:
        t.close()


def test_min_liste_lik_lista_gir_ingen_linje(klient):  # noqa: F811
    """Ville feilet hvis linja om Min liste sto når alle aksjene i lista er
    merket, så den gjentar «Blant dem var»."""
    forsiden_med(TEKSTEN)
    lista = _lista()
    assert len(lista) >= 2, lista
    _merk(*lista)
    side = html(klient)
    assert "Børsdagen kort fortalt" in side
    # Rettet 2026-12-20 (story 8.53, ECH1): setningene fra dagsgrunnlag. Var «I Min liste skilte».
    assert "min-liste-linje" not in side
    assert MIN_LISTE_EN not in side and MIN_LISTE_FLERE not in side


def test_min_liste_ulik_lista_gir_linja_som_foer(klient):  # noqa: F811
    """Ville feilet hvis linja forsvant når Min liste er ulik lista."""
    forsiden_med(TEKSTEN)
    lista = _lista()
    _merk(lista[0])
    assert "min-liste-linje" in html(klient)


def _linja(andre: str) -> str:
    linje = Linje(tekst="I Min liste skilte", aksjer=(), andre=andre, slutt=" seg ut.")
    with app_modul.app.test_request_context("/"):
        return render_template_string(
            '{% from "_ki_oppsett.html" import min_liste with context %}{{ min_liste(l) }}',
            l=linje,
            antall_sjekker=3,
            parametre=STANDARD,
        )


def test_og_andre_seg_ut_i_samme_punkt():
    """Ville feilet hvis «seg ut.» sto etter lista, adskilt fra «og 6 andre»."""
    ut = _linja("6 andre")
    assert '<li class="ki-andre">og 6 andre seg ut.</li></ul>' in ut, ut
    assert '</ul><span class="ki-slutt">' not in ut, ut
