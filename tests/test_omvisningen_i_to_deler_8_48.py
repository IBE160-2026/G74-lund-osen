"""Story 8.48: omvisningen i to deler (spec-8-48-omvisningen-i-to-deler.md).

Instruksjonen 13.12 kl. 23:47 og funnet fra brukertest 3. Rekkefølgen er én
liste i omvisning.py, og den gamle settes tilbake med én linje. Del 1 og del 2
har hver sin teller, valgsteget står mellom dem, og ingen tekst ber brukeren
trykke på noe på siden. Testbasene ligger i tmp_path (conftest.py, regel 22),
og ingen test gjør nettkall (AD-8). Logikken i skriptet kjøres med Node når
Node finnes. Knappene, laget over siden og valgene prøves i nettleseren i
test_omvisningen_i_to_deler_8_48_nettleser.py.
"""

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

import app as app_modul
import omvisning
from test_omvisningen_8_37c import dataene, demomal, ekte, ektemal, klient, tekst  # noqa: F401

ROT = Path(__file__).resolve().parents[1]
SKRIPTET = ROT / "src" / "static" / "hjelp.js"
NODE = shutil.which("node")

# Gruppens numre (fra tabellen i 8.37c) er oversatt til koden i
# spesifikasjonen, «Gruppens numre mot koden». «15 Kursgrafen» er 15 og 16.
DEL_1 = [1, 2, 6, 13, 14, 15, 16, 17, 18, 5, 12, 24, 3]
DEL_2 = [4, 7, 8, 10, 11, 9, 23, 25, 26, 19, 20, 21, 27, 22, 28, 29, 30]
VALGSTEGET = 0
FRA_MIN_LISTE = "/min-liste?vis=alle"
FRA_KODET = "fra=%2Fmin-liste%3Fvis%3Dalle"

# Valgsteget, ordrett fra instruksjonen (steg 2).
VALGTITTEL = "Omvisning del 1 er ferdig"
VALGTEKST = (
    "Vil du utforske appen selv, eller fortsette til del 2, «Slik bruker du resten av appen»? Den forteller om "
    "sortering, dagen med ord fra KI, hovedindeksen, notatene, Min liste, hele Børsometeret og innstillingene."
)
VALGGRAATT = "Omvisningen finner du igjen under «Omvisning» øverst."


def _numrene(**valg) -> list[int]:
    return [s["nr"] for s in omvisning.omvisningen(**valg)]


# --- Rekkefølgen ----------------------------------------------------------------


class TestRekkefoelgen:
    def test_demoen_har_del_1_valgsteget_og_del_2(self):
        """AK1: ville feilet hvis stegene sto i nummerrekkefølge, et steg
        manglet eller sto i feil del, eller valgsteget ikke sto mellom delene."""
        assert _numrene(demo=True) == [*DEL_1, VALGSTEGET, *DEL_2]

    def test_den_ekte_er_uten_investorsiden(self):
        """AK1: steg 20 står bare i demoen, også i del 2."""
        assert _numrene(demo=False) == [*DEL_1, VALGSTEGET, *[n for n in DEL_2 if n != 20]]

    def test_delene_og_valgsteget(self):
        """Ville feilet hvis et steg hadde feil del, eller et annet steg enn
        valgsteget var merket som valg."""
        for s in omvisning.omvisningen(demo=True):
            ventet = 1 if s["nr"] in DEL_1 or s["nr"] == VALGSTEGET else 2
            assert (s["del"], s["valg"]) == (ventet, s["nr"] == VALGSTEGET), s["nr"]

    def test_titlene_i_del_1_er_gruppens(self):
        """Ville feilet hvis oversettelsen fra gruppens numre ga et annet steg
        enn titlene i instruksjonen: Velkommen, Eksempelet, steget om å gå inn
        på en aksje, aksjen fra eksempelet, Hvorfor [navn] fikk, kursgrafen
        (to steg), Signalet forklart, dag for dag, Tabellen, Dine egne aksjer,
        Bransjene og spørsmålstegnene."""
        titlene = {s["nr"]: s["tittel"] for s in omvisning.omvisningen(demo=True)}
        assert [titlene[n] for n in DEL_1 if n not in (3, 6, 14)] == [
            "Velkommen til OSE Signal",
            "Hvorfor skiller en aksje seg ut?",
            "Her er aksjen fra eksempelet",
            "Linjene i grafen",
            "Merkene på kurslinja",
            "Signalet forklart, med og uten KI",
            "Hva skjedde dag for dag?",
            "Tabellen: alle aksjene",
            "Dine egne aksjer",
            "Bransjene: én rute per aksje",
        ]
        assert titlene[14].startswith("Hvorfor ")

    def test_antallet_i_hver_del_per_versjon(self):
        """AK3: telleren regnes av stegene i delen: 13 i del 1, og i del 2 17 i
        demoen og 16 i den ekte, færre med «Notater» av."""

        def antall(**valg):
            steg = omvisning.omvisningen(**valg)
            return [sum(1 for s in steg if s["del"] == d and not s["valg"]) for d in (1, 2)]

        assert antall(demo=True) == [13, 17]
        assert antall(demo=False) == [13, 16]
        assert antall(demo=True, notater=False) == [13, 15]
        assert antall(demo=False, notater=False) == [13, 14]


class TestDenGamleRekkefoelgen:
    def test_settes_tilbake_med_en_linje(self):
        """AK2: ville feilet hvis rekkefølgen sto mer enn ett sted, eller den
        gamle ikke var 1–30."""
        kilde = (ROT / "src" / "omvisning.py").read_text(encoding="utf-8")
        assert len(re.findall(r"^REKKEFOELGE = ", kilde, re.MULTILINE)) == 1
        assert omvisning.REKKEFOELGE == omvisning.TO_DELER
        assert omvisning.GAMMEL_REKKEFOELGE == tuple(range(1, 31))

    def test_den_gamle_virker_som_foer(self, monkeypatch):
        """AK2: med den gamle lista er omvisningen som før 8.48: 1–30, uten
        valgsteg og deler, og steg 27 på Min liste."""
        monkeypatch.setattr(omvisning, "REKKEFOELGE", omvisning.GAMMEL_REKKEFOELGE)
        steg = omvisning.omvisningen(demo=True)
        assert [s["nr"] for s in steg] == list(range(1, 31))
        assert {(s["del"], s["valg"], s["fra"]) for s in steg} == {(0, False, "")}
        sju = next(s for s in steg if s["nr"] == 27)
        assert (sju["side"], sju["adresse"]) == ("min_liste", "/min-liste?vis=alle")
        assert [s["nr"] for s in omvisning.omvisningen(demo=False)] == [n for n in range(1, 31) if n != 20]


class TestAksjesidenFraMinListe:
    def test_stegene_paa_aksjesiden_i_del_2_har_fra(self):
        """AK8: ville feilet hvis steg 19, 21, 27 eller 22 sto et annet sted
        enn på aksjesiden åpnet fra Min liste, eller et steg i del 1 hadde fra."""
        steg = {s["nr"]: s for s in omvisning.omvisningen(demo=True)}
        for nr in (19, 21, 27, 22):
            assert (steg[nr]["side"], steg[nr]["adresse"], steg[nr]["fra"]) == ("aksje", "", FRA_MIN_LISTE), nr
        assert all(steg[nr]["fra"] == "" for nr in (13, 14, 15, 16, 17, 18))
        assert steg[20]["side"] == "investorside"

    def test_appen_godtar_fra(self):
        """AK8: lenken øverst heter «‹ Min liste» med fra fra omvisningen."""
        kom = app_modul.les_fra(FRA_MIN_LISTE)
        assert (kom.kjent, kom.navn, kom.adresse) == (True, "Min liste", FRA_MIN_LISTE)

    def test_aksjesiden_fra_min_liste_har_stegene(self, klient):  # noqa: F811
        """AK8: aksjesiden med fra har teksten til steg 19, 21, 27 og 22, og
        lenken tilbake til Min liste."""
        aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
        side = klient.get(f"{aksjen}?{FRA_KODET}").data.decode("utf-8")
        assert re.search(r'<a class="tilbake" href="/min-liste\?vis=alle">.*?Min liste</a>', side), side[:2000]
        steg = {s["nr"]: s for s in dataene(side)["steg"]}
        assert all(steg[nr]["html"] for nr in (19, 21, 27, 22))
        assert 'id="notatknapp"' in side


# --- Valgsteget -----------------------------------------------------------------


class TestValgsteget:
    def test_teksten_ordrett(self, klient):  # noqa: F811
        """AK4: ville feilet hvis tittelen, avsnittet eller det grå var endret."""
        steg = next(s for s in dataene(klient.get("/").data.decode("utf-8"))["steg"] if s["nr"] == VALGSTEGET)
        assert (steg["tittel"], steg["side"], steg["adresse"], steg["valg"]) == (VALGTITTEL, "oversikt", "/", True)
        t = tekst(steg["html"])
        assert VALGTEKST in t and VALGGRAATT in t, t

    def test_valgsteget_i_den_ekte(self, ekte):  # noqa: F811
        steg = next(s for s in dataene(ekte.get("/").data.decode("utf-8"))["steg"] if s["nr"] == VALGSTEGET)
        assert VALGTEKST in tekst(steg["html"])


# --- Tekstene -------------------------------------------------------------------


def _sidene(k) -> dict[str, str]:
    oversikten = k.get("/").data.decode("utf-8")
    aksjen = dataene(oversikten)["aksjen"]
    symbol = aksjen.removeprefix("/aksje/")
    return {
        "oversikt": oversikten,
        "aksje": k.get(aksjen).data.decode("utf-8"),
        "aksje fra Min liste": k.get(f"{aksjen}?{FRA_KODET}").data.decode("utf-8"),
        "investorside": k.get(f"/investorside/{symbol}").data.decode("utf-8"),
        "boersometer": k.get("/boersometer").data.decode("utf-8"),
        "min_liste": k.get("/min-liste?vis=alle").data.decode("utf-8"),
        "folg": k.get("/folg").data.decode("utf-8"),
        "innstillinger": k.get("/innstillinger").data.decode("utf-8"),
    }


def oppfordringer(t: str) -> list[str]:
    """Steder der «trykk» ber brukeren gjøre noe: «trykk» som ikke er et
    substantiv («et trykk», «ett trykk», «To trykk», «et nytt trykk»), og
    «trykke» som ikke står etter «kan du» (mønsteret «Når omvisningen er
    ferdig, kan du trykke på …»)."""
    ut = []
    for m in re.finditer(r"\b(trykke|trykk)\b", t, re.IGNORECASE):
        foer = t[: m.start()]
        if m.group(1).lower() == "trykke":
            godt = foer.endswith("kan du ")
        else:
            godt = re.search(r"\b(et|ett|to|nytt)\s+$", foer, re.IGNORECASE) is not None
        if not godt:
            ut.append(t[max(0, m.start() - 40) : m.end() + 30])
    return ut


class TestIngenTrykkSomOppfordring:
    def test_vakten_kjenner_de_gamle_tekstene(self):
        """Vakten finner tekstene fra før 8.48 og godtar de nye formene."""
        for gammel in (
            "Trykk på Brattfjell Energi i tabellen, så ser du de samme tre sjekkene med tallene bak.",
            "Lurer du på noe? Trykk på ?",
            "tom stjerne: ikke i Min liste. Trykk for å legge den til",
            "Lukk: trykk på ? igjen, eller på Lukk.",
            "trykk igjen for å lukke",
        ):
            assert oppfordringer(gammel), gammel
        for ny in (
            "Når omvisningen er ferdig, kan du trykke på et selskap for å gå rett til aksjesiden.",
            "Etter et trykk på «Følg»",
            "Følg en aksje med ett trykk",
            "To trykk gir motsatt vei.",
            "et nytt trykk lukker tabellen",
        ):
            assert not oppfordringer(ny), ny

    @pytest.mark.parametrize("versjon", ["demo", "ekte"])
    def test_ingen_tekst_ber_om_et_trykk(self, request, versjon):
        """AK9: ville feilet hvis en tittel eller en tekst i et steg, på en
        av sidene, ba brukeren trykke på noe, som i steg 2, 6 og 11 i
        brukertest 3."""
        k = request.getfixturevalue("klient" if versjon == "demo" else "ekte")
        funnet = []
        for navn, side in _sidene(k).items():
            # Investorsiden (steg 20) står bare i demoen, og har ingen omvisning
            # i den ekte versjonen.
            if versjon == "ekte" and navn == "investorside":
                assert 'id="omvisning"' not in side
                continue
            for s in dataene(side)["steg"]:
                for stykke in (s["tittel"], tekst(s["html"])):
                    funnet += [(navn, s["nr"], f) for f in oppfordringer(stykke)]
        assert not funnet, funnet


class TestDeNyeTekstene:
    @pytest.fixture
    def stegene(self, klient):  # noqa: F811
        ut = {}
        for side in _sidene(klient).values():
            for s in dataene(side)["steg"]:
                if s["html"]:
                    ut.setdefault(s["nr"], s)
        return ut

    def test_steg_2_viser_til_neste_steg(self, stegene):
        """Steg 3 i instruksjonen: «Trykk på [navn] i tabellen …» blir
        «Neste steg viser hvor du går inn på aksjesiden for [navn].»"""
        t = tekst(stegene[2]["html"])
        navn = re.search(r"Et eksempel fra .*?: (.*?) fikk", t).group(1)
        assert f"Neste steg viser hvor du går inn på aksjesiden for {navn}." in t, t
        assert "Trykk på" not in t

    @pytest.mark.parametrize(
        ("nr", "setning"),
        [
            (3, "Når omvisningen er ferdig, kan du trykke på ? ved en overskrift for å få en forklaring."),
            (
                6,
                "Når omvisningen er ferdig, kan du trykke på et selskap for å gå rett til aksjesiden. Det virker "
                "overalt der et selskap står.",
            ),
            (11, "når omvisningen er ferdig, kan du trykke på merket over en søyle for å gå rett til aksjen"),
        ],
    )
    def test_steg_3_6_og_11_med_moensteret(self, stegene, nr, setning):
        """Steg 3 i instruksjonen: «trykk på …» blir «Når omvisningen er
        ferdig, kan du trykke på …» i steg 3, 6 og 11."""
        assert setning in tekst(stegene[nr]["html"]), tekst(stegene[nr]["html"])

    def test_steg_23_star_alene_i_del_2(self, stegene):
        """Steg 2 i instruksjonen: steg 24 står i del 1, så steg 23 viser
        ikke til det."""
        t = tekst(stegene[23]["html"])
        assert "Slik leser du børsometeret: fargene, rammene og størrelsen." in t
        assert "Neste steg viser dem på kartet." not in t

    def test_den_gamle_rekkefoelgen_viser_ikke_til_feil_steg(self, klient, monkeypatch):  # noqa: F811
        """Med den gamle rekkefølgen er steg 3 etter steg 2, så setningen om
        neste steg står ikke der, og steg 23 viser til kartet i steg 24 som før."""
        monkeypatch.setattr(omvisning, "REKKEFOELGE", omvisning.GAMMEL_REKKEFOELGE)
        to = next(s for s in dataene(klient.get("/").data.decode("utf-8"))["steg"] if s["nr"] == 2)
        assert to["html"] and "Neste steg viser hvor" not in tekst(to["html"])
        steg = {s["nr"]: s for s in omvisning.omvisningen(demo=True, side="boersometer")}
        assert "Neste steg viser dem på kartet." in tekst(steg[23]["html"])


# --- Logikken i skriptet, med Node --------------------------------------------


@pytest.mark.skipif(NODE is None, reason="Node finnes ikke på maskinen")
class TestSkriptetMedNode:
    def _kjoer(self, uttrykk: str):
        kode = f"const o = require({json.dumps(str(SKRIPTET))}); console.log(JSON.stringify({uttrykk}));"
        svar = subprocess.run([NODE, "-e", kode], capture_output=True, text=True, timeout=60)
        assert svar.returncode == 0, svar.stderr
        return json.loads(svar.stdout)

    STEG = (
        '[{"nr":1,"del":1,"valg":false,"side":"oversikt","adresse":"/","anker":[]},'
        '{"nr":2,"del":1,"valg":false,"side":"oversikt","adresse":"/","anker":[]},'
        '{"nr":0,"del":1,"valg":true,"side":"oversikt","adresse":"/","anker":[]},'
        '{"nr":4,"del":2,"valg":false,"side":"oversikt","adresse":"/","anker":[]},'
        '{"nr":7,"del":2,"valg":false,"side":"oversikt","adresse":"/","anker":[]},'
        '{"nr":20,"del":2,"valg":false,"side":"investorside","adresse":"","anker":[]}]'
    )

    def test_telleren_for_hver_del(self):
        """AK3: ville feilet hvis telleren talte begge delene sammen, talte
        valgsteget, eller talte et steg som hoppes over."""
        assert self._kjoer(f"o.teller({self.STEG}, 0, [])") == "Del 1: 1 av 2"
        assert self._kjoer(f"o.teller({self.STEG}, 1, [])") == "Del 1: 2 av 2"
        assert self._kjoer(f"o.teller({self.STEG}, 2, [])") == ""
        assert self._kjoer(f"o.teller({self.STEG}, 3, [])") == "Del 2: 1 av 3"
        assert self._kjoer(f"o.teller({self.STEG}, 4, [20])") == "Del 2: 2 av 2"

    def test_telleren_uten_deler_som_foer(self):
        """AK2: uten del er telleren «Steg n av N»."""
        steg = '[{"nr":1,"side":"oversikt","anker":[]},{"nr":2,"side":"oversikt","anker":[]}]'
        assert self._kjoer(f"o.teller({steg}, 1, [])") == "Steg 2 av 2"
        steg0 = '[{"nr":1,"del":0,"valg":false,"side":"oversikt"},{"nr":2,"del":0,"valg":false,"side":"oversikt"}]'
        assert self._kjoer(f"o.teller({steg0}, 0, [])") == "Steg 1 av 2"

    def test_hoppene_for_delen(self):
        """AK6: del 2 hopper over del 1 og valgsteget, hele omvisningen
        hopper over valgsteget, og del 1 hopper ikke over noe (del 2 nås med
        «Fortsett til del 2»)."""
        assert self._kjoer(f"o.hoppForDelen({self.STEG}, '2')") == [1, 2, 0]
        assert self._kjoer(f"o.hoppForDelen({self.STEG}, 'hele')") == [0]
        assert self._kjoer(f"o.hoppForDelen({self.STEG}, '1')") == []
        assert self._kjoer(f"o.hoppForDelen({self.STEG}, null)") == []

    def test_del_2_starter_paa_steg_4_og_tilbake_kan_ikke_trykkes(self):
        h = f"o.hoppForDelen({self.STEG}, '2')"
        assert self._kjoer(f"o.nesteSteg({self.STEG}, 0, 1, 'oversikt', '/', () => true, {h})") == 3
        assert self._kjoer(f"o.knappene({self.STEG}, 3, 'oversikt', '/', () => true, {h})")["tilbake"] is False

    def test_hele_gaar_forbi_valgsteget(self):
        h = f"o.hoppForDelen({self.STEG}, 'hele')"
        assert self._kjoer(f"o.nesteSteg({self.STEG}, 2, 1, 'oversikt', '/', () => true, {h})") == 3

    def test_tre_ganger_og_ikke_etter_del_1(self):
        """AK10: ville feilet hvis omvisningen åpnet seg selv en fjerde gang,
        etter at del 1 var gått gjennom, med «ja» fra før, eller et annet sted
        enn på oversikten."""
        for vist, ventet in [(None, True), ("1", True), ("2", True), ("3", False), ("ja", False)]:
            assert self._kjoer(f"o.skalAapneSelv('oversikt', {json.dumps(vist)}, false)") is ventet, vist
        assert self._kjoer("o.skalAapneSelv('oversikt', o.DEL1, false)") is False
        assert self._kjoer("o.skalAapneSelv('aksje', null, false)") is False
        assert self._kjoer("o.skalAapneSelv('oversikt', null, true)") is False
        assert self._kjoer("o.GANGER") == 3
        assert self._kjoer("[o.etterAapning(null), o.etterAapning('1'), o.etterAapning('2')]") == ["1", "2", "3"]

    def test_aksjesiden_med_fra(self):
        """AK8: adressen til aksjesiden i del 2 har fra, kodet som appen leser det."""
        s = '{"nr":19,"side":"aksje","adresse":"","fra":"/min-liste?vis=alle"}'
        assert self._kjoer(f"o.adresse({s}, '/aksje/BRFE')") == f"/aksje/BRFE?{FRA_KODET}"
        uten = '{"nr":13,"side":"aksje","adresse":"","fra":""}'
        assert self._kjoer(f"o.adresse({uten}, '/aksje/BRFE')") == "/aksje/BRFE"
        assert self._kjoer(f"o.adresse({s}, null)") is None


# --- Gruppens svar 14.12 kl. 10:50 ----------------------------------------------


class TestAvsluttTilHoeyre:
    """Spørsmål 11 (M5): knappen som avslutter, står til høyre, som AK43 c i
    8.44 (svaret 12.12 kl. 16:30). Plassen i nettleseren prøves i
    test_knappene_paa_samme_sted_i_begge_delene."""

    def test_hjelpen_sier_til_hoeyre(self):
        """Ville feilet med «til venstre» i docs/hjelp.md."""
        hjelpen = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert (
            "Knappen som avslutter, har sin egen plass til høyre, rett foran «Tilbake»: «Lukk», «Utforsk selv» "
            "etter del 1 og «Ferdig» i det siste steget, der «Neste» ikke kan trykkes." in hjelpen
        )
        assert "egen plass til venstre" not in hjelpen

    def test_stilarket_skyver_ikke_avslutt_til_venstre(self):
        """Ville feilet med margin-right: auto på .omvisning-lukk, som la
        knappen til venstre i boksen."""
        stil = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
        assert not re.search(r"\.omvisning-lukk\s*\{[^}]*margin-right:\s*auto", stil)


class TestNoeklenePerVersjon:
    """Spørsmål 10 (M4), gruppens svar 14.12 kl. 10:50: «ja» fra før følger
    regelen fra 8.44. Gangene står i én nøkkel for demoen og én for den ekte
    versjonen, med 8.44s navn, og den gamle nøkkelen ose-omvisning-vist leses
    ikke. Ville feilet med den gamle nøkkelen, eller én nøkkel for begge."""

    def test_skriptet_leser_ikke_den_gamle_noekkelen(self):
        skriptet = SKRIPTET.read_text(encoding="utf-8")
        assert '"ose-omvisning-vist"' not in skriptet and "'ose-omvisning-vist'" not in skriptet

    @pytest.mark.skipif(NODE is None, reason="Node finnes ikke")
    def test_en_noekkel_for_hver_versjon(self):
        kode = (
            f"const o = require({json.dumps(str(SKRIPTET))}); console.log(JSON.stringify("
            "[o.vistNoekkel('demo'), o.vistNoekkel('ekte'), o.iFanenNoekkel('demo'), o.iFanenNoekkel('ekte')]));"
        )
        svar = subprocess.run([NODE, "-e", kode], capture_output=True, text=True, timeout=60)
        assert svar.returncode == 0, svar.stderr
        assert json.loads(svar.stdout) == [
            "ose-omvisning-demo",
            "ose-omvisning-ekte",
            "ose-omvisning-i-fanen-demo",
            "ose-omvisning-i-fanen-ekte",
        ]

    def test_demoen_sier_demo(self, klient):  # noqa: F811
        assert 'data-versjon="demo"' in klient.get("/").data.decode("utf-8")

    def test_den_ekte_sier_ekte(self, ekte):  # noqa: F811
        assert 'data-versjon="ekte"' in ekte.get("/").data.decode("utf-8")
