"""Story 8.39: overskriften og linja under på Børsometer (svaret 07.12 kl.
00:50, spørsmål 5, 6, 12 og 18 i spec-8-39-kursgrafen.md, gruppens svar 10.12
kl. 20:00).

Overskriften lages av appen fra snittet per bransje med faste setninger, uten
KI. Testbasene ligger i tmp_path (regel 22), og ingen test gjør nettkall
(AD-8).
"""

import ast
import re
import sqlite3
from datetime import date
from pathlib import Path
from types import SimpleNamespace

import pytest

import app as app_modul
import boersometer
from boersometer import Bransje
from markedsoversikt import maalte_aksjer
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401

ROT = Path(__file__).resolve().parents[1]
FREDAG = date(2026, 10, 9)


def _b(navn: str, *endringer) -> Bransje:
    return Bransje(navn=navn, ruter=tuple(SimpleNamespace(endring=e) for e in endringer))


def _h1(html: str) -> str:
    # Lagt til 2026-12-11 (gjennomgangen, T6): h1 har klassen setning når
    # overskriften er en setning.
    treff = re.search(r'<h1 class="overskrift[^"]*">(.*?)<button', html, re.S)
    assert treff, "overskriften mangler"
    return " ".join(treff.group(1).split())


class TestAK16Setningene:
    def test_steg_mest_og_falt_mest(self):
        """Gruppens eksempel. Ville feilet uten funksjonen (før byggingen)."""
        b = [_b("Energi", -2.0, -1.0), _b("Sjømat", 1.0, 3.0), _b("Finans", 0.5, 0.7)]
        assert boersometer.overskriften(b, FREDAG) == "Sjømat steg mest, energi falt mest fredag"

    def test_i_perioden(self):
        """Ville feilet hvis en periode ga ukedagen i stedet for «i perioden».
        Lagt til 2026-12-11 (gjennomgangen, TH20)."""
        b = [_b("Energi", -2.0, -1.0), _b("Sjømat", 1.0, 3.0)]
        assert boersometer.overskriften(b, FREDAG, periode=True) == "Sjømat steg mest, energi falt mest i perioden"

    def test_alle_opp_og_alle_ned(self):
        """Spørsmål 5: ville feilet hvis alle opp eller alle ned ga «… steg mest»
        uten å si at alle gjorde det (TH20). Lagt til
        2026-12-11 (gjennomgangen, T4, gruppens svar kl. 12:15): «Alle
        bransjene med minst to aksjer»."""
        opp = [_b("Energi", 1.0, 1.2), _b("Sjømat", 2.0, 3.0)]
        assert boersometer.overskriften(opp, FREDAG) == "Alle bransjene med minst to aksjer steg fredag, sjømat mest"
        ned = [_b("Energi", -1.0, -3.0), _b("Sjømat", -1.0, -0.4)]
        assert boersometer.overskriften(ned, FREDAG) == "Alle bransjene med minst to aksjer falt fredag, energi mest"

    def test_bransjer_med_en_aksje_telles_ikke(self):
        """Ville feilet hvis en bransje med bare én aksje, eller bare én med
        endring, ble telt (MINST_I_BRANSJEN, som KI-teksten). Lagt til
        2026-12-11 (T4): setningen sier at den gjelder bransjene med minst to
        aksjer, så Energi og Kraft ned står ikke i strid med den."""
        b = [_b("Energi", -5.0), _b("Kraft", -4.0, None), _b("Sjømat", 1.0, 3.0), _b("Finans", 0.5, 0.7)]
        assert boersometer.overskriften(b, FREDAG) == "Alle bransjene med minst to aksjer steg fredag, sjømat mest"

    def test_ingen_bransje_med_to_aksjer(self):
        """Spørsmål 5: uten en bransje som telles, står «Børsometer» som før."""
        assert boersometer.overskriften([_b("Energi", -5.0), _b("Kraft", 1.0)], FREDAG) == "Børsometer"
        assert boersometer.overskriften([], FREDAG) == "Børsometer"

    def test_bare_en_bransje(self):
        """Spørsmål 18: ville feilet med «steg mest» når bare én bransje
        telles (TH20, lagt til 2026-12-11)."""
        assert boersometer.overskriften([_b("Sjømat", 1.0, 3.0)], FREDAG) == "Sjømat steg fredag"
        assert boersometer.overskriften([_b("Energi", -1.0, -3.0)], FREDAG) == "Energi falt fredag"

    def test_likt_snitt_slik_det_vises(self):
        """Spørsmål 18: ville feilet hvis bare én av to bransjer med likt snitt
        slik det vises ble nevnt (TH20, lagt til 2026-12-11)."""
        b = [_b("Sjømat", 1.0, 3.0), _b("Kraft", 2.001, 1.999), _b("Energi", -1.0, -2.0)]
        assert boersometer.overskriften(b, FREDAG) == "Sjømat og kraft steg mest, energi falt mest fredag"

    def test_null_er_verken_opp_eller_ned(self):
        """Spørsmål 18: ville feilet hvis 0,00 % slik det vises ble regnet som
        opp eller ned, eller ingen opp ga mer enn «… falt mest» (TH20, lagt
        til 2026-12-11)."""
        b = [_b("Sjømat", 0.001, -0.002), _b("Energi", -1.0, -2.0)]
        assert boersometer.overskriften(b, FREDAG) == "Energi falt mest fredag"
        b = [_b("Sjømat", 0.001, -0.002), _b("Energi", 1.0, 2.0)]
        assert boersometer.overskriften(b, FREDAG) == "Energi steg mest fredag"

    def test_demoen(self, klient):  # noqa: F811
        """Ville feilet med «Børsometer» alene, som før."""
        h1 = _h1(klient.get("/boersometer").get_data(as_text=True))
        assert h1 != "Børsometer" and re.fullmatch(r"[A-ZÆØÅ][\wæøå ,]+ (fredag|i perioden)", h1), h1

    def test_den_ekte(self, ekte):  # noqa: F811
        """Ville feilet med «Børsometer» alene i den ekte versjonen, eller
        uten ukedagen og «i perioden» (TH20, lagt til 2026-12-11)."""
        h1 = _h1(ekte.get("/boersometer").get_data(as_text=True))
        assert h1 != "Børsometer" and h1.endswith(" fredag"), h1
        assert _h1(ekte.get("/boersometer?periode=1-mnd").get_data(as_text=True)).endswith(" i perioden")


class TestAK17UtenKI:
    def test_boersometer_importerer_ikke_ki(self):
        """Ville feilet hvis modulen med overskriften importerte KI-laget."""
        kilde = (ROT / "src" / "boersometer.py").read_text(encoding="utf-8")
        moduler = set()
        for node in ast.walk(ast.parse(kilde)):
            if isinstance(node, ast.Import):
                moduler |= {a.name for a in node.names}
            elif isinstance(node, ast.ImportFrom):
                moduler.add(node.module or "")
        assert not [m for m in moduler if m.startswith(("ki", "modell", "ollama", "anthropic", "openai"))], moduler
        assert "def overskriften(" in kilde

    def test_lik_med_ki_av_og_paa(self, ekte, monkeypatch):  # noqa: F811
        """Ville feilet hvis overskriften fulgte bryteren for KI."""
        monkeypatch.setattr(app_modul, "_ki_er_paa", lambda: True)
        paa = _h1(ekte.get("/boersometer").get_data(as_text=True))
        monkeypatch.setattr(app_modul, "_ki_er_paa", lambda: False)
        av = _h1(ekte.get("/boersometer").get_data(as_text=True))
        assert paa == av and paa != "Børsometer"


def _uten_siste_kurs(symbol: str) -> None:
    """Testbasen (lagring_sqlite.BASE_STI, under tmp_path) uten den siste
    kursen for symbol, så aksjen er i lista, men mangler kurs siste børsdag."""
    import lagring_sqlite

    tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
    try:
        tilkobling.execute("DELETE FROM kurs WHERE symbol = ? AND dato = ?", (symbol, FREDAG.isoformat()))
        tilkobling.commit()
    finally:
        tilkobling.close()


class TestAK18OgAK19LinjaUnder:
    def test_demoen_18_i_9_uten_forklaring(self, klient):  # noqa: F811
        """Vokter: demoen har alle 18 målt, så linja står som før og uten
        forklaring (svaret 07.12 kl. 00:50)."""
        html = klient.get("/boersometer").get_data(as_text=True)
        assert "18 aksjer i 9 bransjer" in html and "tallforklaring" not in html

    def test_en_aksje_uten_kurs_telles_ikke(self, ekte):  # noqa: F811
        """Ville feilet med x = len(ruter), som teller en aksje uten kurs
        (app.py 1176), eller uten forklaringslinja med grunnen."""
        _uten_siste_kurs("SGNT")
        html = ekte.get("/boersometer").get_data(as_text=True)
        # SGNT er alene i Telekom, så bransjene blir 8.
        assert "Oslo Børs · fredag 09.10 · 17 aksjer i 8 bransjer" in html
        assert '<p class="meta tallforklaring">1 har ikke tall fredag: 1 mangler kurs.</p>' in html
        assert "Tabellen har" not in html.split('tallforklaring">', 1)[1].split("</p>", 1)[0]

    def test_ingen_forklaring_med_vis_dagen(self, ekte):  # noqa: F811
        """Vokter: ingen forklaringslinje med «Vis dagen» når alle aksjene
        har kurs dagen (SGNT mangler bare 09.10). Lagt til 2026-12-11
        (gjennomgangen, T5): med «Vis dagen» står grunnene for dagen når en
        aksje mangler kurs den dagen (test_rettingene_8_39.py)."""
        _uten_siste_kurs("SGNT")
        html = ekte.get("/boersometer?dag=2026-10-08").get_data(as_text=True)
        assert "tallforklaring" not in html

    def test_grunnene_fra_samme_funksjon(self):
        """Spørsmål 6: ville feilet hvis oversikten og Børsometer ikke fikk
        grunnene fra maalte_aksjer, eller oversikten ikke hadde «Tabellen har»
        foran (TH20, lagt til 2026-12-11)."""
        from kursdata import Kursrad

        rad = Kursrad(dato=FREDAG, slutt=10.0, justert_slutt=10.0, volum=1)
        m = maalte_aksjer([[rad], []], FREDAG, venter=1)
        assert m.grunner == "2 har ikke tall fredag: 1 venter på henting, 1 mangler kurs."
        assert m.forklaring == "Tabellen har 3 aksjer. " + m.grunner


class TestAK20Steg22:
    def test_overskriften_i_steg_22(self):
        """Spørsmål 7: ville feilet med «Hvilke bransjer steg, og hvilke falt?
        Det står over hver bransje.» som før."""
        import omvisning
        from test_omvisningen_8_37c import tekst

        for demo_ in (True, False):
            steg = next(s for s in omvisning.omvisningen(demo=demo_, side="boersometer") if s["nr"] == 22)
            assert tekst(steg["html"]).startswith(
                "Hele lista på ett blikk. Overskriften sier hvilke bransjer som steg og falt mest. Snittet for hver "
                "bransje står over den."
            )


@pytest.mark.parametrize("adresse", ["/boersometer", "/boersometer?periode=1-uke"])
def test_tittelen_i_fanen_staar(klient, adresse):  # noqa: F811
    """Vokter: fanen heter fortsatt «Børsometer – OSE Signal»."""
    assert "<title>Børsometer – OSE Signal</title>" in klient.get(adresse).get_data(as_text=True)
