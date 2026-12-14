"""Story 8.37c: rettingene etter gruppens svar 09.12 kl. 01:35 på G1–G12,
gjennomgangen av PR 1 (spec-8-37c-omvisningen.md).

Her står det som prøves uten nettleser: sidene fra Flasks testklient og de
rene funksjonene i skriptet med Node. Ringene, fokuset, tastene og
lagringen prøves i test_omvisningen_8_37c_nettleser_svarene.py. Testbasene
ligger i tmp_path (conftest.py, regel 22), og ingen test gjør nettkall (AD-8).
"""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

import app as app_modul
import omvisning
from signalberegning import STANDARD
from test_omvisningen_8_37c import _eksempel, _klient, dataene, demomal, klient, steget, tekst  # noqa: F401
from test_raadordene_9_12 import raadene


@pytest.fixture(autouse=True)
def _den_gamle_rekkefoelgen(monkeypatch):
    """Story 8.48: testene her gjelder den gamle rekkefølgen, 1–30, som
    settes tilbake med én linje i omvisning.py. Omvisningen i to deler
    prøves i test_omvisningen_i_to_deler_8_48.py og
    test_omvisningen_i_to_deler_8_48_nettleser.py."""
    monkeypatch.setattr(omvisning, "REKKEFOELGE", omvisning.GAMMEL_REKKEFOELGE)


ROT = Path(__file__).resolve().parents[1]
SKRIPTET = ROT / "src" / "static" / "hjelp.js"
NODE = shutil.which("node")

SIDENE = ["/", "/min-liste?vis=alle", "/boersometer", "/folg", "/innstillinger"]


class TestG1UtenAksjer:
    """Svaret på G1 og AKF13: uten aksjer i basen står verken omvisningen
    eller «Omvisning», så den ikke åpner seg selv med tomme bokser og bruker
    opp den første gangen."""

    @pytest.mark.parametrize("adresse", SIDENE)
    def test_tom_base(self, monkeypatch, adresse):
        """Ville feilet hvis en side uten aksjer i basen hadde stegene eller
        knappen (BL1, ECH1: tom base før den første hentingen)."""
        monkeypatch.delenv(app_modul.I_DEMO, raising=False)
        side = _klient(monkeypatch).get(adresse).data.decode("utf-8")
        assert 'id="omvisning"' not in side and "omvisning-start" not in side, adresse

    def test_demoen_uten_demobasen(self, monkeypatch):
        """Ville feilet hvis oversikten i demoen uten demobasen hadde stegene."""
        monkeypatch.setenv(app_modul.I_DEMO, "1")
        side = _klient(monkeypatch).get("/").data.decode("utf-8")
        assert 'id="omvisning"' not in side and "omvisning-start" not in side

    def test_basefeil(self):
        """Gjennomgangen av rettingene (ECH9): ville feilet hvis en side som
        ikke får lest basen, hadde omvisningen."""
        from flask import g

        with app_modul.app.test_request_context("/boersometer"):
            g.basefeil = "OperationalError"
            assert app_modul._omvisningen()["omvisning"] is None

    @pytest.mark.parametrize("adresse", SIDENE)
    def test_med_aksjer_staar_knappen(self, klient, adresse):  # noqa: F811
        """Vokter: ville feilet hvis rettingen tok knappen bort også når
        basen har aksjer."""
        side = klient.get(adresse).data.decode("utf-8")
        assert 'id="omvisning"' in side and 'class="sideknapp omvisning-start" hidden' in side, adresse


class TestTekstene:
    def test_g5_gul_kant_er_3_av_3(self, klient):  # noqa: F811
        """Svaret på G5: kanten står bare ved 3 av 3. Ville feilet hvis steg
        17 sa at kanten betyr at dagen skilte seg ut, eller kanten sto ved
        andre dager enn 3 av 3."""
        oversikten = klient.get("/").data.decode("utf-8")
        side = klient.get(dataene(oversikten)["aksjen"]).data.decode("utf-8")
        sytten = tekst(steget(side, 18)["html"])
        # Story 8.42 (spørsmål 10, gruppens svar 10.12 kl. 20:05): «Gul strek», som boksen på oversikten.
        assert "Gul strek: 3 av 3 den dagen." in sytten and "Gul kant: dagen skilte seg ut" not in sytten
        malen = (ROT / "src" / "templates" / "aksje.html").read_text(encoding="utf-8")
        assert "{% elif dag.vurdering and dag.vurdering.styrke == antall_sjekker %} alle{% endif %}" in malen
        stilen = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
        assert "li.dag.alle { box-shadow: inset 4px 0 0 var(--oransje); }" in stilen

    def test_g6_eksempelnotatet_er_brukerens_ord(self):
        """Svaret på G6: eksempelnotatet i steg 20 står som gruppen skrev det."""
        html_ = str(omvisning._innhold(21, STANDARD, True, _eksempel(), 2026, 15))
        assert '<p class="notattekst">Ser på den igjen senere.</p>' in html_

    def test_th5_klassene_i_unntakene_staar_i_malene(self):
        """Gjennomgangen av rettingene (TH5): merkene testen for TH7 godtar at
        mangler i testbasene («Laget av KI» om dagen og en dag i ettertid),
        står i malene. Ville feilet hvis en av klassene fikk nytt navn."""
        maler = ROT / "src" / "templates"
        oversikten = (maler / "index.html").read_text(encoding="utf-8")
        aksjen = (maler / "aksje.html").read_text(encoding="utf-8")
        boersdagen = oversikten.split('id="boersdagen-kort-fortalt"', 1)[1].split("</section>", 1)[0]
        assert "merke-ki" in boersdagen
        assert 'id="signalet-dag-for-dag"' in aksjen and "{% if dag.ettertid %} ettertid{% endif %}" in aksjen

    def test_g7_foer_musa_over_grafen(self, klient):  # noqa: F811
        """Svaret på G7: steg 16 (steg 15 før spørsmål 21 i 8.39) sier «Før musa
        over grafen for å se tallene hver dag.», og rådordtesten stopper den ikke."""
        setningen = "Før musa over grafen for å se tallene hver dag."
        assert raadene(setningen) == []
        oversikten = klient.get("/").data.decode("utf-8")
        femten = tekst(steget(klient.get(dataene(oversikten)["aksjen"]).data.decode("utf-8"), 16)["html"])
        assert femten.endswith(setningen) and "Pek på grafen" not in femten


@pytest.mark.skipif(NODE is None, reason="Node finnes ikke på maskinen")
class TestSkriptetMedNode:
    def _kjoer(self, uttrykk: str):
        kode = f"const o = require({json.dumps(str(SKRIPTET))}); console.log(JSON.stringify({uttrykk}));"
        svar = subprocess.run([NODE, "-e", kode], capture_output=True, text=True, timeout=60)
        assert svar.returncode == 0, svar.stderr
        return json.loads(svar.stdout)

    STEG = (
        '[{"nr":1,"side":"oversikt","adresse":"/","anker":[]},{"nr":2,"side":"oversikt","adresse":"/","anker":["a"]},'
        '{"nr":8,"side":"oversikt","adresse":"/?sorter=endring&orden=synkende","anker":[]},'
        '{"nr":9,"side":"oversikt","adresse":"/","anker":["b"]},{"nr":13,"side":"aksje","adresse":"","anker":["c"]}]'
    )
    UTEN_B = "(s) => !s.anker.includes('b')"

    def test_g3_stegene_som_mangler_paa_siden(self):
        """Svaret på G3: ville feilet hvis et steg her uten det det ringer,
        ikke ble funnet, eller et steg på en annen side eller adresse ble
        regnet som manglende."""
        assert self._kjoer(f"o.mangler({self.STEG}, 'oversikt', '/', {self.UTEN_B})") == [9]
        assert self._kjoer(f"o.mangler({self.STEG}, 'oversikt', '/?sorter=endring&orden=synkende', () => false)") == [8]
        assert self._kjoer(f"o.mangler({self.STEG}, 'aksje', '/aksje/X', {self.UTEN_B})") == []

    def test_g3_telleren_hopper_ikke_over_et_tall(self):
        """Svaret på G3: telleren trekker fra stegene den får i hopp, også dem
        som manglet på siden sin. Gjennomgangen av rettingene (TH4): teller er
        ikke endret av rettingen og vokter bare dette; at stegene som manglet,
        kommer med, prøves i test_g3_stegene_som_mangler_paa_siden og i
        nettleseren (test_g3_telleren_teller_bare_stegene_som_vises)."""
        assert self._kjoer(f"o.teller({self.STEG}, 4, [9])") == "Steg 4 av 4"
        assert self._kjoer(f"o.teller({self.STEG}, 4, [])") == "Steg 5 av 5"

    def test_ech5_et_steg_som_finnes_igjen_telles(self):
        """Gjennomgangen av rettingene (ECH5): ville feilet hvis et steg som
        manglet på siden, men finnes nå, ble stående som manglende, så
        telleren viste «Steg 0 av N»."""
        naa = "(s) => s.nr !== 2"
        assert self._kjoer(f"o.oppdaterMangler([9, 2], {self.STEG}, 'oversikt', '/', {naa})") == [2]
        assert self._kjoer(f"o.oppdaterMangler([], {self.STEG}, 'oversikt', '/', {self.UTEN_B})") == [9]
        assert self._kjoer(f"o.oppdaterMangler([9], {self.STEG}, 'aksje', '/aksje/X', () => true)") == [9]

    def test_th3_fortsett(self):
        """G12 (TH3): ville feilet hvis omvisningen fortsatte på en side
        brukeren gikk til selv, med en gammel eller ødelagt tilstand, eller
        mistet retningen."""
        tilstand = json.dumps(json.dumps({"i": 2, "retning": -1, "adresse": "/"}))
        assert self._kjoer(f"o.fortsett({tilstand}, '/', 5)") == {"i": 2, "retning": -1}
        assert self._kjoer(f"o.fortsett({tilstand}, '/?vis=min', 5)") is None
        assert self._kjoer(f"o.fortsett({tilstand}, '/', 2)") is None
        for gal in ('"x"', '"null"', '"[]"', json.dumps(json.dumps({"i": -1, "retning": 1, "adresse": "/"}))):
            assert self._kjoer(f"o.fortsett({gal}, '/', 5)") is None, gal
        halv = json.dumps(json.dumps({"i": 1.5, "retning": 1, "adresse": "/"}))
        assert self._kjoer(f"o.fortsett({halv}, '/', 5)") is None
        annen = json.dumps(json.dumps({"i": 1, "retning": 7, "adresse": "/"}))
        assert self._kjoer(f"o.fortsett({annen}, '/', 5)") == {"i": 1, "retning": 1}

    def test_th3_paa_siden(self):
        """G12 (TH3): ville feilet hvis en feilside med samme adresse, eller
        et steg som ikke finnes, ble regnet som siden steget står på."""
        assert self._kjoer(f"o.paaSiden({self.STEG}, 0, 'oversikt')") is True
        assert self._kjoer(f"o.paaSiden({self.STEG}, 4, 'oversikt')") is False
        assert self._kjoer(f"o.paaSiden({self.STEG}, 9, 'oversikt')") is False

    def test_th3_starten_er_oversikten_uten_valg(self):
        """G12 (TH3, spørsmål 18): ville feilet hvis omvisningen startet på
        oversikten med et valg, så steg 2 og 5 viste en filtrert tabell."""
        assert self._kjoer("o.startHer('oversikt', '/')") is True
        for side, her in (
            ("oversikt", "/?vis=min"),
            ("oversikt", "/?sorter=endring&orden=synkende"),
            ("aksje", "/aksje/X"),
            ("min_liste", "/"),
        ):
            assert self._kjoer(f"o.startHer({json.dumps(side)}, {json.dumps(her)})") is False, (side, her)


class TestPR2:
    """Svarene kl. 01:35 på G15, G16, G19 og G20 (TH6) i gjennomgangen av PR 2."""

    def test_g15_full_liste_i_steg_28(self, klient):  # noqa: F811
        """Ville feilet hvis steg 28 med full liste sa «Følg – legger aksjen
        til», eller ikke forklarte «Lista er full» med teksten siden viser."""
        import valg

        html_ = steget(klient.get("/folg").data.decode("utf-8"), 29)["html"]
        # Story 8.38 (AK50, tillegg 2): teksten ved «Lista er full».
        assert '<span class="lista-full">Lista er full</span>' in html_
        assert "Taket er 18. Fjern eller bytt ut en først." in tekst(html_)
        _ = valg
        assert "Legger aksjen til" not in html_

    def test_g20_th6_ikke_full_gjennom_appen(self, klient):  # noqa: F811
        """G20 (TH6): ville feilet hvis steg 27 og 28 hadde teksten om full
        liste etter at en aksje er fjernet, gjennom appen."""
        import valg

        svar = klient.post("/fjern", data={"symbol": "HAVR", "tilbake": "oversikten"})
        assert svar.status_code == 303 and "feil=" not in svar.headers["Location"]
        side = klient.get("/folg").data.decode("utf-8")
        assert valg.FULL not in tekst(steget(side, 28)["html"])
        tjueaatte = steget(side, 29)["html"]
        assert valg.FULL not in tekst(tjueaatte) and "Legger aksjen til i lista di." in tekst(tjueaatte)

    def test_g16_over_hver_bransje(self):
        """Ville feilet hvis steg 22 ikke sa at snittet står over hver bransje.

        Lagt til 2026-12-10 (story 8.39, spørsmål 7, gruppens svar 10.12 kl.
        20:00): overskriften på Børsometer sier nå hvilke bransjer som steg og
        falt mest (svaret 07.12 kl. 00:50), så steget nevner den. Før krevde
        testen at ordet «overskriften» ikke sto i steget."""
        tjueto = tekst(omvisning._innhold(23, STANDARD, True, None, 2026, 15))
        assert "Snittet for hver bransje står over den." in tjueto
        assert "Overskriften sier hvilke bransjer som steg og falt mest." in tjueto

    def test_g19_og_r3_velgeren_for_utenfor_maalingen(self):
        """Svaret 09.12 kl. 11:12 på R3: den lille ringen går rundt det første
        «Utenfor målingen» i lista, og rullingen tar den inn; en ring som ikke
        kommer i vinduet, tegnes ikke (hjelp.js)."""
        steg = next(s for s in omvisning.omvisningen(demo=True) if s["nr"] == 29)
        assert "1:#foelgbare .utenformerke" in steg["ringer"]
        assert "#foelgbare tr:nth-child(-n+3)" in steg["anker"]

    def test_g15_et_bytte_er_ikke_full_liste(self, klient):  # noqa: F811
        """Svaret på G15: i et bytte sier radene «Bytt inn», ikke «Lista er
        full». Ville feilet hvis steg 27 eller 28 hadde teksten om full liste
        på /folg?bytt=."""
        import valg

        side = klient.get("/folg?bytt=HAVR").data.decode("utf-8")
        for nr in (27, 28):
            html_ = steget(side, nr)["html"]
            assert valg.FULL not in tekst(html_) and "Lista er full" not in html_, nr


class TestGjennomgangenAvRettingene:
    """De lave fra gjennomgangen av rettingene som gjelder PR 2."""

    def test_bl6_lista_er_full_i_boksen_som_i_appen(self):
        """BL6: ville feilet hvis «Lista er full» i boksen sto i vanlig farge,
        ikke dempet som i lista."""
        stilen = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
        assert ".omvisning .lista-full { color: var(--dempet); white-space: nowrap; }" in stilen

    def test_th8_steg_28_i_et_bytte_sier_bytt_inn(self, klient):  # noqa: F811
        """TH8: ville feilet hvis steg 28 sa «Følg» på /folg?bytt=, der
        knappen på radene heter «Bytt inn»."""
        side = klient.get("/folg?bytt=HAVR").data.decode("utf-8")
        assert ">Bytt inn</a>" in side
        html_ = steget(side, 29)["html"]
        # Svaret på S6 og S9 (10.12 kl. 00:05): knappen er en kopi fra raden, og
        # setningen under «Venter på henting» heter etter den (Gruppens svar 14.12 kl. 19:03–19:06: hvert merke på egen linje med setningen under).
        assert 'data-klon="#foelgbare td.valg a.knapp"' in html_
        t = tekst(html_)
        assert "Vises etter Bytt inn." in t and "Legger aksjen til i lista di i stedet for den du bytter ut." in t
        assert ">Følg</span>" not in html_
        vanlig = steget(klient.get("/folg").data.decode("utf-8"), 29)["html"]
        assert "Bytt inn" not in vanlig
