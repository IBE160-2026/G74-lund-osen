"""Story 8.44: funnene i den ekte versjonen 11.12
(spec-8-44-funnene-i-den-ekte-versjonen.md).

Hver test skal ha feilet mot koden fra før byggingen, og docstringen sier
hvordan. Demoen og den ekte versjonen bruker testbaser under tmp_path
(regel 22), og ingen test gjør nettkall (AD-8). Nettlesertestene står i
test_funnene_8_44_nettleser.py.
"""

import html
import json
import re
import sqlite3
import subprocess
from datetime import date, datetime
from pathlib import Path

import pytest

import app as app_modul
import ki_visning
import lagring_sqlite
from dagene import setning_om_dagene
from ki_dagen import DAGSPROMPTVERSJON
from ki_oppsett import min_liste_oppsett
from ki_visning import DAGEN_UTEN, bygg_dagsvisning
from kilogg import Emne, KIRad
from test_ki_dagen import FREDAG, TEKSTEN, forsiden_med, grunnlaget
from test_ki_visning import skriv_kirad
from test_omvisningen_8_37c import NODE, SKRIPTET, _klient, demomal, ekte, ektemal, klient  # noqa: F401
from test_raadordene_9_12 import raadene

ROT = Path(__file__).resolve().parents[1]
SRC = ROT / "src"
MALENE = SRC / "templates"


def side(k, adresse: str) -> str:
    svar = k.get(adresse)
    assert svar.status_code == 200, (adresse, svar.status_code)
    return svar.data.decode("utf-8")


def synlig(stykke: str) -> str:
    """Teksten uten tagger, uten det som bare er for skjermleseren."""
    uten = re.sub(r'<span class="skjult">.*?</span>', " ", stykke, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", uten)).split())


def tekst(stykke: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", stykke)).split())


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


# --- A. «Signalet forklart» -------------------------------------------------


class TestAK2PositivNDager:
    """AK2 (U160, spørsmål 6): pillen og «· N dager» i stedet for modellens
    ord. Demoteksten for BRFE har alle fire retningene."""

    def _delen(self, k) -> str:
        s = side(k, "/aksje/BRFE")
        i = s.index("De siste 20 børsdagene</h3>")
        return s[i : s.index("</ul>", s.index('class="ki-retningene"', i)) + 5]

    def test_pillen_og_dagene(self, klient):  # noqa: F811
        """Ville feilet hvis leddet sto som «Positiv positivt 10» som før,
        eller med «1 dager» i entall."""
        d = synlig(self._delen(klient))
        for ledd in ("Positiv · 10 dager", "Negativ · 2 dager", "Blandet · 2 dager", "Ingen · 1 dag"):
            assert ledd in d, d
        assert "positivt" not in d and "uten retning" not in d and "1 dager" not in d

    def test_tallet_har_prikket_strek(self, klient):  # noqa: F811
        """Ville feilet hvis tallet i leddet sto uten <span class="tall">."""
        assert '· <span class="tall">10</span> dager' in self._delen(klient)

    def test_skjermleseren_faar_hele_setningen(self, klient):  # noqa: F811
        """Ville feilet hvis setningen med modellens ord ikke sto for
        skjermleseren."""
        skjult = re.findall(r'<span class="skjult">(.*?)</span>', self._delen(klient), flags=re.S)
        assert any(
            tekst(s)
            == "Av de 15 vurderte børsdagene av de siste 20 var signalet positivt 10, negativt 2, blandet 2 og "
            "uten retning 1."
            for s in skjult
        ), skjult

    def test_det_synlige_er_skjult_for_skjermleseren(self, klient):  # noqa: F811
        """Gjennomgangen 13.12 (TH6): setningen leses bare én gang. Ville
        feilet uten aria-hidden="true" på ul.ki-retningene eller på spennet
        med teksten etter setningen for skjermleseren (_ki_oppsett.html)."""
        delen = self._delen(klient)
        assert '<ul class="ki-retningene" aria-hidden="true">' in delen
        assert '<ul class="ki-retningene">' not in delen
        assert re.search(r'<span class="skjult">[^<]+</span><span aria-hidden="true">[^<]', delen), delen


# --- A3. Dagene og formene (AK3) ----------------------------------------------


class TestAK3FormeneOgDagene:
    """AK3 og spørsmål 5: KI-formene er urørt, og setningen om dagene står
    ikke når rekka er én dag."""

    @pytest.mark.parametrize("annen_dag", [False, True])
    def test_ingen_setning_ved_en_dag(self, annen_dag):
        """Ville feilet med «Signalet ble slik i dag.» eller «… denne dagen.»
        som før."""
        assert setning_om_dagene(1, False, annen_dag, fra=date(2026, 11, 3), i_aar=2026) is None

    def test_flere_dager_og_minst_som_foer(self):
        """Vern: setningene for flere dager og «minst» står (besto før)."""
        assert setning_om_dagene(2, False, fra=date(2026, 11, 3), i_aar=2026).startswith("Signalet har vært slik i")
        assert setning_om_dagene(1, True, fra=date(2026, 11, 3), i_aar=2026).startswith("Signalet har vært slik minst")

    def test_ux_loggen_har_u158_til_u160(self):
        """Ville feilet uten radene i ux-loggen, og uten at U159 sier at de
        to setningene om hovedindeksen er KI-former og står."""
        logg = (ROT / "docs" / "ux-logg.md").read_text(encoding="utf-8")
        for u in ("U158", "U159", "U160"):
            assert f"| {u} |" in logg, u
        u159 = next(linje for linje in logg.splitlines() if linje.startswith("| U159 |"))
        assert "Aksjen gikk samme vei som hovedindeksen." in u159 and "KI-form" in u159
        assert "Signalet ble slik denne dagen." in u159


# --- B. Notatkortet ----------------------------------------------------------


def _linja(k) -> tuple[int, int]:
    """Id-en til kortet og linja for BRFE (linja fra 01.10 i demoen)."""
    tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI if not _er_demo() else lagring_sqlite.demo_sti())
    try:
        (kort,) = tilkobling.execute("SELECT id FROM notat WHERE symbol = 'BRFE'").fetchone()
        (linje,) = tilkobling.execute("SELECT id FROM notatlinje WHERE notat = ?", (kort,)).fetchone()
    finally:
        tilkobling.close()
    return kort, linje


def _er_demo() -> bool:
    import os

    return bool(os.environ.get(app_modul.I_DEMO))


def _linjene(k) -> list[tuple]:
    tilkobling = sqlite3.connect(lagring_sqlite.demo_sti() if _er_demo() else lagring_sqlite.BASE_STI)
    try:
        return tilkobling.execute("SELECT notat, dato, tekst, laget FROM notatlinje ORDER BY laget, id").fetchall()
    finally:
        tilkobling.close()


def _kortene() -> list[tuple]:
    tilkobling = sqlite3.connect(lagring_sqlite.demo_sti() if _er_demo() else lagring_sqlite.BASE_STI)
    try:
        return tilkobling.execute("SELECT id, symbol, dato, tekst, laget FROM notat ORDER BY id").fetchall()
    finally:
        tilkobling.close()


@pytest.fixture
def med_notater(request, versjon):
    """Den ekte testbasen har notatene fra demoen."""
    if not _er_demo():
        from demo import skriv_demonotatene

        tilkobling = lagring_sqlite.aapne_base(lagring_sqlite.BASE_STI)
        try:
            if not tilkobling.execute("SELECT 1 FROM notat").fetchone():
                skriv_demonotatene(tilkobling)
        finally:
            tilkobling.close()
    return versjon


class TestAK4SlettLinja:
    """AK4 og AK6: «Slett linja» ved hver linje, som sletter bare den linja."""

    @pytest.mark.parametrize("adresse", ["/aksje/BRFE", "/min-liste"])
    def test_knappen_staar_ved_linja(self, med_notater, adresse):
        """Ville feilet uten knappen «Slett linja» med id-en til linja."""
        _kort, linje = _linja(med_notater)
        s = side(med_notater, adresse)
        skjema = re.search(r'<form class="slett-linje"[^>]*action="/aksje/BRFE/notat/linje/slett".*?</form>', s, re.S)
        assert skjema, adresse
        assert f'name="linje" value="{linje}"' in skjema.group() and ">Slett linja</button>" in skjema.group()

    def test_knappen_staar_i_panelet(self, med_notater):
        """Ville feilet uten knappen i malen for panelet."""
        s = side(med_notater, "/")
        mal = s[s.index('<template id="notatpanel-mal">') : s.index("</template>", s.index("notatpanel-mal"))]
        assert ">Slett linja</button>" in mal

    def test_bak_vis_alle_linjene(self, med_notater):
        """Ville feilet hvis en linje bak «Vis alle linjene (N)» sto uten
        knappen. BRFE får fire linjer til, så den eldste er skjult."""
        tilkobling = lagring_sqlite.aapne_base(lagring_sqlite.demo_sti() if _er_demo() else lagring_sqlite.BASE_STI)
        try:
            lager = lagring_sqlite.SqliteNotatlager(tilkobling)
            for i in range(4):
                lager.legg_til(
                    "BRFE", date(2026, 10, 2 + i), f"Linje {i}.", datetime(2026, 10, 2 + i, 23, 0).astimezone()
                )
        finally:
            tilkobling.close()
        s = side(med_notater, "/aksje/BRFE")
        start = s.index('<details class="alle-linjer">')
        skjulte = s[start : s.index("</details>", start)]
        assert skjulte.count(">Slett linja</button>") >= 1
        start = s.index('id="notatkort-BRFE"')
        kort = s[start : s.index('class="notatknapper"', start)]
        assert kort.count(">Slett linja</button>") == 5

    def test_sletter_bare_den_linja(self, med_notater):
        """Ville feilet uten ruta (404), eller hvis kortet, det første
        notatet eller en annen linje ble slettet."""
        kort, linje = _linja(med_notater)
        tilkobling = lagring_sqlite.aapne_base(lagring_sqlite.demo_sti() if _er_demo() else lagring_sqlite.BASE_STI)
        try:
            lagring_sqlite.SqliteNotatlager(tilkobling).legg_til(
                "BRFE", date(2026, 10, 5), "En linje til.", datetime(2026, 10, 5, 23, 0).astimezone()
            )
        finally:
            tilkobling.close()
        foer_kort, foer_linjer = _kortene(), _linjene(med_notater)
        etterpaa_foer = synlig(side(med_notater, "/aksje/BRFE").split('class="etterpaa"', 1)[1].split("</div>", 1)[0])
        svar = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje), "vis": ""})
        assert svar.status_code == 303
        assert _kortene() == foer_kort
        assert _linjene(med_notater) == [r for r in foer_linjer if r[2] != foer_linjer[0][2]]
        assert len(_linjene(med_notater)) == len(foer_linjer) - 1
        s = side(med_notater, "/aksje/BRFE")
        assert synlig(s.split('class="etterpaa"', 1)[1].split("</div>", 1)[0]) == etterpaa_foer
        assert "Signalet nå:" in s and kort

    @pytest.mark.parametrize("hvordan", ["annet_kort", "ukjent", "annen_aksje"])
    def test_ingen_sletting_utenfor_kortet(self, med_notater, hvordan):
        """Ville feilet hvis en linje i et annet kort, en ukjent id eller en
        linje for en annen aksje ble slettet (som slett_notat)."""
        _kort, linje = _linja(med_notater)
        foer = _linjene(med_notater)
        if hvordan == "annet_kort":
            svar = med_notater.post("/aksje/KVST/notat/linje/slett", data={"linje": str(linje)})
        elif hvordan == "ukjent":
            svar = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": "999999"})
        else:
            svar = med_notater.post("/aksje/NLYS/notat/linje/slett", data={"linje": str(linje)})
        assert svar.status_code in (303, 400)
        assert _linjene(med_notater) == foer

    def test_knappen_sier_starten_av_linja(self, med_notater):
        """Gjennomgangen 13.12 (BL10): ville feilet hvis aria-label på «Slett
        linja» bare sa dagen, som før."""
        s = side(med_notater, "/aksje/BRFE")
        assert 'aria-label="Slett linja fra torsdag 01.10, «Eksempel: kursen falt mer …»">Slett linja</button>' in s

    def test_starten(self):
        """BL10: fire ord, med « …» bare når det er flere."""
        from notater import starten

        assert starten("En to tre fire fem") == "En to tre fire …"
        assert starten("En to tre fire") == "En to tre fire"
        assert starten("  En   to ") == "En to"

    def test_ugyldig_id_gir_400(self, med_notater):
        assert med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": "x"}).status_code == 400

    def test_ingen_redigering(self):
        """Ville feilet hvis en rute eller en knapp endret teksten eller
        datoen i en linje."""
        regler = [r.rule for r in app_modul.app.url_map.iter_rules()]
        assert not [r for r in regler if re.search(r"endre|rediger", r)]
        assert "UPDATE notatlinje" not in (SRC / "lagring_sqlite.py").read_text(encoding="utf-8")


class TestAK5Angre:
    """AK5 (spørsmål 4, svaret kl. 18:40): kvitteringen og «Angre», med
    linja i minnet til webserveren."""

    def test_kvittering_og_angre(self, med_notater):
        """Ville feilet uten kvitteringen, uten «Angre», eller hvis linja kom
        tilbake med en annen dato, tekst, tid eller plass."""
        _kort, linje = _linja(med_notater)
        foer = _linjene(med_notater)
        svar = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje), "vis": ""})
        adresse = svar.headers["Location"]
        assert adresse.endswith("#notatkort-BRFE"), adresse
        s = side(med_notater, adresse)
        assert "Linja fra torsdag 01.10, «Eksempel: kursen falt mer …», er slettet." in synlig(s)
        angre = re.search(r'<form class="angre-linje"[^>]*action="(/aksje/BRFE/notat/linje/angre)".*?</form>', s, re.S)
        assert angre and '<button type="submit" class="knapp liten">Angre</button>' in angre.group()
        felt = dict(re.findall(r'<input type="hidden" name="(\w+)" value="([^"]*)">', angre.group()))
        tilbake = med_notater.post(angre.group(1), data=felt)
        assert tilbake.status_code == 303
        assert _linjene(med_notater) == foer

    def test_angre_bare_en_gang(self, med_notater):
        """Ville feilet hvis «Angre» to ganger satte inn linja to ganger."""
        _kort, linje = _linja(med_notater)
        foer = _linjene(med_notater)
        s = side(
            med_notater,
            med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje)}).headers["Location"],
        )
        angre = re.search(r'<form class="angre-linje".*?</form>', s, re.S).group()
        felt = dict(re.findall(r'<input type="hidden" name="(\w+)" value="([^"]*)">', angre))
        med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt)
        med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt)
        assert _linjene(med_notater) == foer

    def test_etter_omstart_ingen_kvittering(self, med_notater, monkeypatch):
        """Gjennomgangen 13.12 (BL9): kvitteringen står bare når nøkkelen
        finnes i minnet. Ville feilet hvis kvitteringen, med eller uten
        «Angre», sto når linja ikke lenger er i minnet (en omstart), som før."""
        _kort, linje = _linja(med_notater)
        adresse = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje)}).headers["Location"]
        app_modul.SLETTEDE_LINJER.clear()
        s = side(med_notater, adresse)
        assert "er slettet." not in synlig(s)
        assert 'class="angre-linje"' not in s

    def test_hjelpen_sier_til_omstart(self):
        """BL9: ville feilet hvis hjelpen ikke sa at «Angre» bare virker til
        appen startes på nytt."""
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert "«Angre» virker bare til appen startes på nytt." in hjelp

    def test_to_trykk_gir_samme_kvittering(self, med_notater):
        """Gjennomgangen 13.12 (BL8 og ECH4): ville feilet hvis et nytt trykk
        på «Slett linja» for linja som nettopp ble slettet, ga en side uten
        kvittering og uten «Angre», så linja ikke kunne settes tilbake."""
        _kort, linje = _linja(med_notater)
        foer = _linjene(med_notater)
        forste = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje)}).headers["Location"]
        andre = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje)}).headers["Location"]
        assert andre == forste
        s = side(med_notater, andre)
        angre = re.search(r'<form class="angre-linje".*?</form>', s, re.S).group()
        felt = dict(re.findall(r'<input type="hidden" name="(\w+)" value="([^"]*)">', angre))
        med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt)
        assert _linjene(med_notater) == foer

    def _angre(self, k, sti: str) -> dict:
        s = side(k, sti)
        angre = re.search(r'<form class="angre-linje".*?</form>', s, re.S).group()
        return dict(re.findall(r'<input type="hidden" name="(\w+)" value="([^"]*)">', angre))

    def test_en_annen_dato_gir_ingen_kvittering(self, med_notater):
        """Gjennomgangen 13.12 (TH5): nøkkelen gjelder bare dagen linja
        hadde. Ville feilet hvis adressen med en annen dato ga kvittering."""
        _kort, linje = _linja(med_notater)
        adresse = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje)}).headers["Location"]
        assert ",2026-10-01," in adresse, adresse
        s = side(med_notater, adresse.replace(",2026-10-01,", ",2026-10-02,"))
        assert "er slettet." not in synlig(s) and 'class="angre-linje"' not in s

    def test_en_annen_aksje_faar_ikke_linja(self, med_notater):
        """TH5: ville feilet hvis nøkkelen for en linje i BRFE ga kvittering
        hos KVST, eller «Angre» hos KVST satte inn linja eller brukte opp
        nøkkelen."""
        _kort, linje = _linja(med_notater)
        foer = _linjene(med_notater)
        adresse = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje)}).headers["Location"]
        felt = self._angre(med_notater, adresse)
        noekkel = felt["angre"]
        s = side(med_notater, f"/aksje/KVST?slettet=KVST,2026-10-01,{noekkel}#notatkort-KVST")
        assert "er slettet." not in synlig(s)
        etter = _linjene(med_notater)
        assert med_notater.post("/aksje/KVST/notat/linje/angre", data=felt).status_code == 303
        assert _linjene(med_notater) == etter
        med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt)
        assert _linjene(med_notater) == foer

    def test_bare_de_siste_i_minnet(self, med_notater):
        """TH5: høyst SLETTEDE_MAKS linjer i minnet. Etter SLETTEDE_MAKS + 1
        slettinger virker ikke «Angre» for den første, men for den siste.
        Ville feilet hvis minnet vokste uten grense, eller den nyeste ble
        tatt ut i stedet for den eldste."""
        app_modul.SLETTEDE_LINJER.clear()
        kort, _linje = _linja(med_notater)
        sti = lagring_sqlite.demo_sti() if _er_demo() else lagring_sqlite.BASE_STI
        tilkobling = lagring_sqlite.aapne_base(sti)
        try:
            lager = lagring_sqlite.SqliteNotatlager(tilkobling)
            for i in range(app_modul.SLETTEDE_MAKS):
                lager.legg_til("BRFE", date(2026, 10, 2), f"Linje {i}.", datetime(2026, 10, 2, 23, 0).astimezone())
            ider = [r[0] for r in tilkobling.execute("SELECT id FROM notatlinje WHERE notat = ? ORDER BY id", (kort,))]
        finally:
            tilkobling.close()
        assert len(ider) == app_modul.SLETTEDE_MAKS + 1
        adressene = [
            med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(i)}).headers["Location"] for i in ider
        ]
        assert len(app_modul.SLETTEDE_LINJER) == app_modul.SLETTEDE_MAKS
        assert "er slettet." not in synlig(side(med_notater, adressene[0]))
        forste = adressene[0].split("slettet=", 1)[1].split("#", 1)[0].split(",")[2]
        med_notater.post("/aksje/BRFE/notat/linje/angre", data={"angre": forste})
        assert _linjene(med_notater) == []
        med_notater.post("/aksje/BRFE/notat/linje/angre", data=self._angre(med_notater, adressene[-1]))
        assert len(_linjene(med_notater)) == 1

    def test_ingen_kvittering_av_adressen_alene(self, med_notater):
        """Ville feilet hvis en adresse med en dato ga kvittering for en
        aksje uten kort (som GT6)."""
        s = side(med_notater, "/aksje/HVDO?slettet=HVDO,2026-10-01#notatkort-HVDO")
        assert "er slettet." not in synlig(s)


def _panelmalen(s: str) -> str:
    """Malen for panelet «Mine notater» på siden."""
    start = s.index('<template id="notatpanel-mal">')
    return s[start : s.index("</template>", start)]


class TestM5KvitteringenIMinListeOgPanelet:
    """Gjennomgangen 13.12, M5 (TH4), gruppens svar kl. 13:02: kvitteringen
    og «Angre» etter «Slett linja» i Min liste og i panelet, ikke bare på
    aksjesiden."""

    KVITTERINGEN = "Linja fra torsdag 01.10, «Eksempel: kursen falt mer …», er slettet."

    @pytest.mark.parametrize(
        ("vis", "adressen"), [("min-liste", "/min-liste"), ("min-liste-alle", "/min-liste?vis=alle")]
    )
    def test_i_min_liste(self, med_notater, vis, adressen):
        """Ville feilet hvis svaret fra Min liste kom uten slettet=, for
        eksempel uten kvitteringen i _tilbake_til_notatene for Min liste,
        eller «Angre» ikke satte linja tilbake og sendte tilbake dit."""
        _kort, linje = _linja(med_notater)
        foer = _linjene(med_notater)
        adresse = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje), "vis": vis}).headers[
            "Location"
        ]
        assert adresse.startswith(adressen) and "slettet=BRFE," in adresse, adresse
        assert adresse.endswith("#notatkort-BRFE"), adresse
        s = side(med_notater, adresse)
        start = s.index('id="notatkort-BRFE"')
        kort = s[start : s.index('class="notatknapper"', start)]
        assert self.KVITTERINGEN in synlig(kort)
        assert self.KVITTERINGEN not in synlig(_panelmalen(s))
        angre = re.search(r'<form class="angre-linje".*?</form>', kort, re.S).group()
        felt = dict(re.findall(r'<input type="hidden" name="(\w+)" value="([^"]*)">', angre))
        assert felt.get("vis") == vis, felt
        svar = med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt)
        assert svar.headers["Location"].startswith(adressen), svar.headers["Location"]
        assert _linjene(med_notater) == foer

    def test_i_panelet(self, med_notater):
        """Ville feilet hvis svaret fra panelet kom uten slettet=…,panel, så
        kvitteringen ikke sto i kortet i panelet, eller sto i kortet nederst
        i Min liste i stedet."""
        _kort, linje = _linja(med_notater)
        foer = _linjene(med_notater)
        adresse = med_notater.post(
            "/aksje/BRFE/notat/linje/slett", data={"linje": str(linje), "tilbake": "/min-liste"}
        ).headers["Location"]
        assert adresse.startswith("/min-liste?") and ",panel" in adresse, adresse
        assert adresse.endswith("#notatpanel-kort-BRFE"), adresse
        s = side(med_notater, adresse)
        mal = _panelmalen(s)
        start = mal.index('data-notatkort="BRFE"')
        kort = mal[start : mal.index('class="notatknapper"', start)]
        assert self.KVITTERINGEN in synlig(kort)
        nederst = s[s.index('id="notatkort-BRFE"') :]
        assert self.KVITTERINGEN not in synlig(nederst[: nederst.index('class="notatknapper"')])
        angre = re.search(r'<form class="angre-linje".*?</form>', kort, re.S).group()
        felt = dict(re.findall(r'<input type="hidden" name="(\w+)" value="([^"]*)">', angre))
        felt = {n: html.unescape(v) for n, v in felt.items()}
        svar = med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt)
        assert svar.headers["Location"].startswith("/min-liste"), svar.headers["Location"]
        assert svar.headers["Location"].endswith("#notatpanel-kort-BRFE")
        assert _linjene(med_notater) == foer


class TestH2ToSlettingerIPanelet:
    """Gjennomgangen 13.12, H2 (ECH1), gruppens svar kl. 13:02: _her() tar
    bort slettet= som lagret=, så kvitteringen og «Angre» gjelder den siste
    slettingen."""

    def test_to_slettinger_etter_hverandre(self, med_notater):
        """Ville feilet hvis skjemaene i panelet sendte med slettet= fra den
        første slettingen, som før: da sto kvitteringen for den første
        linja, og «Angre» satte inn den, ikke den siste."""
        kort, linje = _linja(med_notater)
        tilkobling = lagring_sqlite.aapne_base(lagring_sqlite.demo_sti() if _er_demo() else lagring_sqlite.BASE_STI)
        try:
            lagring_sqlite.SqliteNotatlager(tilkobling).legg_til(
                "BRFE", date(2026, 10, 5), "Den andre linja.", datetime(2026, 10, 5, 23, 0).astimezone()
            )
            (andre_id,) = tilkobling.execute(
                "SELECT id FROM notatlinje WHERE notat = ? AND id != ?", (kort, linje)
            ).fetchone()
        finally:
            tilkobling.close()
        foer = _linjene(med_notater)
        forste = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje), "tilbake": "/"})
        mal = _panelmalen(side(med_notater, forste.headers["Location"]))
        tilbake = html.unescape(re.search(r'name="tilbake" value="([^"]*)"', mal).group(1))
        assert "slettet=" not in tilbake, tilbake
        andre = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(andre_id), "tilbake": tilbake})
        adresse = andre.headers["Location"]
        assert adresse.count("slettet=") == 1, adresse
        mal = _panelmalen(side(med_notater, adresse))
        assert "Linja fra mandag 05.10, «Den andre linja.», er slettet." in synlig(mal)
        assert "Eksempel: kursen falt mer" not in synlig(mal.split('class="notatkvittering linjekvittering"', 1)[1])
        angre = re.search(r'<form class="angre-linje".*?</form>', mal, re.S).group()
        felt = dict(re.findall(r'<input type="hidden" name="(\w+)" value="([^"]*)">', angre))
        felt = {n: html.unescape(v) for n, v in felt.items()}
        med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt)
        tekstene = [r[2] for r in _linjene(med_notater)]
        assert "Den andre linja." in tekstene
        assert len(tekstene) == len(foer) - 1

    def test_her_tar_bort_slettet(self, med_notater):
        """Ville feilet hvis slettet= fulgte med i tilbake= i panelet, som
        lagret= ikke gjør."""
        s = side(med_notater, "/?slettet=BRFE,2026-10-01,0123456789abcdef,panel&lagret=BRFE")
        verdiene = re.findall(r'name="tilbake" value="([^"]*)"', _panelmalen(s))
        assert verdiene
        assert not [v for v in verdiene if "slettet=" in v or "lagret=" in v], verdiene


class TestM1EnAnnenAksjeIPanelet:
    """Gjennomgangen 13.12, M1 (ECH2), gruppens svar kl. 13:02: sletter man
    en linje for en annen aksje i panelet, står kvitteringen og «Angre» i
    kortet for den aksjen i panelet."""

    def test_kvitteringen_i_kortet_i_panelet(self, med_notater):
        """Ville feilet hvis kontrollen mot aksjen siden viser (GT6) tok bort
        kvitteringen i panelet, som før: på aksjesiden for KVST ga en
        sletting i kortet for BRFE verken kvittering eller «Angre»."""
        _kort, linje = _linja(med_notater)
        foer = _linjene(med_notater)
        svar = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje), "tilbake": "/aksje/KVST"})
        adresse = svar.headers["Location"]
        assert adresse.startswith("/aksje/KVST?") and adresse.endswith("#notatpanel-kort-BRFE"), adresse
        s = side(med_notater, adresse)
        mal = _panelmalen(s)
        start = mal.index('data-notatkort="BRFE"')
        kort = mal[start : mal.index('class="notatknapper"', start)]
        assert "Linja fra torsdag 01.10, «Eksempel: kursen falt mer …», er slettet." in synlig(kort)
        angre = re.search(r'<form class="angre-linje".*?</form>', kort, re.S).group()
        # Kvitteringen står bare i panelet, ikke i delen nederst på siden.
        assert synlig(s).count("er slettet.") == 1
        felt = dict(re.findall(r'<input type="hidden" name="(\w+)" value="([^"]*)">', angre))
        felt = {n: html.unescape(v) for n, v in felt.items()}
        med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt)
        assert _linjene(med_notater) == foer

    def test_ikke_paa_aksjesiden_for_en_annen_aksje(self, med_notater):
        """GT6 gjelder fortsatt utenfor panelet: adressen for kortet til BRFE
        på aksjesiden for KVST gir ingen kvittering der. Et vern: består også
        før rettingen, som den røde kjøringen 13.12 kl. 22:04–22:11 viste."""
        _kort, linje = _linja(med_notater)
        adresse = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje)}).headers["Location"]
        verdien = adresse.split("slettet=", 1)[1].split("#", 1)[0]
        s = side(med_notater, f"/aksje/KVST?slettet={verdien}")
        assert "er slettet." not in synlig(s)


def _ta_ut(symbol: str, ut: str = "2026-10-12") -> None:
    """Aksjen er tatt ut av lista (aksje.ut), som etter et bytte."""
    tilkobling = lagring_sqlite.aapne_base(lagring_sqlite.demo_sti() if _er_demo() else lagring_sqlite.BASE_STI)
    try:
        with tilkobling:
            tilkobling.execute("UPDATE aksje SET ut = ? WHERE symbol = ?", (ut, symbol))
    finally:
        tilkobling.close()


def _flere_linjer(antall: int, start: int = 2) -> None:
    """BRFE får flere linjer, én per dag fra 2026-10-<start>, så de eldste
    står bak «Vis alle linjene (N)»."""
    tilkobling = lagring_sqlite.aapne_base(lagring_sqlite.demo_sti() if _er_demo() else lagring_sqlite.BASE_STI)
    try:
        lager = lagring_sqlite.SqliteNotatlager(tilkobling)
        for i in range(antall):
            dag = start + i
            lager.legg_til("BRFE", date(2026, 10, dag), f"Linje {i}.", datetime(2026, 10, dag, 23, 0).astimezone())
    finally:
        tilkobling.close()


def _linja_med_laget(linje_id: int) -> tuple[str, str]:
    """Teksten og laget for linja med id-en, fra basen."""
    tilkobling = sqlite3.connect(lagring_sqlite.demo_sti() if _er_demo() else lagring_sqlite.BASE_STI)
    try:
        return tilkobling.execute("SELECT tekst, laget FROM notatlinje WHERE id = ?", (linje_id,)).fetchone()
    finally:
        tilkobling.close()


class TestBL4IdenBrukesIgjen:
    """Gjennomgangen 14.12 (BL4 og ECH1, lav, bygget som foreslått): id-en til
    en slettet linje kan brukes igjen (0017 har ikke AUTOINCREMENT), så et
    nytt trykk på «Slett linja» fra en gammel side skal finne linja med samme
    id og samme laget, og den nyeste når laget mangler."""

    def _slett(self, k, linje: int, laget: str | None) -> str:
        data = {"linje": str(linje), "vis": "min-liste"}
        if laget is not None:
            data["laget"] = laget
        adresse = k.post("/aksje/BRFE/notat/linje/slett", data=data).headers["Location"]
        m = re.search(r"slettet=BRFE,[0-9-]+,([0-9a-f]{16})", adresse)
        assert m, adresse
        return m.group(1)

    def test_et_nytt_trykk_finner_linja_med_samme_laget(self, med_notater):
        """Ville feilet hvis det nye trykket fra siden med linja B ga
        kvitteringen og «Angre» for linja A, som hadde samme id før, fordi
        reserven tok den eldste med id-en."""
        _kort, a = _linja(med_notater)
        _tekst_a, laget_a = _linja_med_laget(a)
        noekkel_a = self._slett(med_notater, a, laget_a)
        _flere_linjer(1)
        _kort, b = _linja(med_notater)
        assert b == a, "id-en ble ikke brukt igjen, så testen prøver ikke funnet"
        _tekst_b, laget_b = _linja_med_laget(b)
        noekkel_b = self._slett(med_notater, b, laget_b)
        assert noekkel_b != noekkel_a
        assert self._slett(med_notater, b, laget_b) == noekkel_b
        assert self._slett(med_notater, a, laget_a) == noekkel_a
        assert self._slett(med_notater, b, None) == noekkel_b

    def test_skjemaet_har_laget(self, med_notater):
        """Ville feilet uten laget i skjemaet «Slett linja»."""
        _kort, a = _linja(med_notater)
        _tekst, laget = _linja_med_laget(a)
        skjema = re.search(r'<form class="slett-linje".*?</form>', side(med_notater, "/aksje/BRFE"), re.S).group()
        assert f'<input type="hidden" name="laget" value="{html.escape(laget)}">' in skjema, skjema


class TestECH6AngretBakVisAlle:
    """Gjennomgangen 14.12 (ECH6, lav, vinduets valg uten ny tekst): etter
    «Angre» for en linje som står bak «Vis alle linjene (N)», står
    <details> åpen, så linja som kom tilbake, er synlig."""

    @pytest.mark.parametrize("vis", ["min-liste", ""])
    def test_details_er_aapen_etter_angre(self, med_notater, vis):
        """Ville feilet hvis «Vis alle linjene» var lukket etter «Angre», som
        før, så det ikke så ut som noe skjedde."""
        _kort, linje = _linja(med_notater)
        _flere_linjer(4)
        adresse = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje), "vis": vis}).headers[
            "Location"
        ]
        angre = re.search(r'<form class="angre-linje".*?</form>', side(med_notater, adresse), re.S).group()
        felt = dict(re.findall(r'<input type="hidden" name="(\w+)" value="([^"]*)">', angre))
        etter = med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt).headers["Location"]
        s = side(med_notater, etter)
        start = s.index('id="notatkort-BRFE"')
        kort = s[start : s.index('class="notatknapper"', start)]
        assert '<details class="alle-linjer" open>' in kort, etter
        skjulte = kort[kort.index("<details") : kort.index("</details>")]
        assert "Eksempel: kursen falt mer" in skjulte

    def test_ikke_aapen_uten_angre(self, med_notater):
        """Et vern: uten «Angre» er «Vis alle linjene» lukket som før, også
        med angret= for en annen aksje i adressen."""
        _flere_linjer(4)
        _kort, linje = _linja(med_notater)
        for adresse in ("/aksje/BRFE", f"/aksje/BRFE?angret=KVST,{linje}"):
            assert '<details class="alle-linjer">' in side(med_notater, adresse), adresse


def test_ech5_et_langt_ord_i_kvitteringen_brytes():
    """Gjennomgangen 14.12 (ECH5, lav, bygget som foreslått): ville feilet
    hvis teksten i kvitteringen etter «Slett linja» ikke kunne brytes inne i
    et langt ord, som en nettadresse, så den gikk ut over kanten ved 390 px.
    Teksten står i et flex-element, som trenger min-width: 0."""
    css = " ".join((SRC / "static" / "stil.css").read_text(encoding="utf-8").split())
    m = re.search(r"\.linjekvittering > span \{([^}]*)\}", css)
    assert m, "ingen regel for teksten i kvitteringen"
    regel = m.group(1)
    assert "min-width: 0" in regel and "overflow-wrap: anywhere" in regel, regel


class TestH1AksjenErTattUt:
    """Gjennomgangen 13.12, H1 (BL1 og ECH3), gruppens svar kl. 13:02: «Slett
    linja» skjules der «Legg til» er skjult, altså for en aksje som er tatt
    ut, og lykkes ikke «Angre» likevel, står «Linja kunne ikke settes
    tilbake.»."""

    def test_ingen_slett_linja_naar_aksjen_er_tatt_ut(self, med_notater):
        """Ville feilet hvis kortet for en aksje som er tatt ut, hadde «Slett
        linja», som før, mens «Legg til» ikke står der."""
        _linja(med_notater)
        _ta_ut("BRFE")
        s = side(med_notater, "/min-liste")
        start = s.index('id="notatkort-BRFE"')
        kort = s[start : s.index('class="notatknapper"', start)]
        assert 'class="legg-til"' not in kort
        assert 'class="slett-linje"' not in kort and ">Slett linja</button>" not in kort

    def test_ingen_slett_linja_noe_sted_naar_aksjen_er_tatt_ut(self, med_notater):
        """Gjennomgangen 14.12 (TH2): ville feilet hvis en linje bak «Vis alle
        linjene», kortet på aksjesiden eller kortet i panelet hadde «Slett
        linja» for en aksje som er tatt ut. BRFE får fire linjer til, så de
        eldste er skjult."""
        _flere_linjer(4)
        _ta_ut("BRFE")
        min_liste = side(med_notater, "/min-liste")
        start = min_liste.index('id="notatkort-BRFE"')
        kortet = min_liste[start : min_liste.index('class="notatknapper"', start)]
        assert "<details" in kortet and "slett-linje" not in kortet
        panelet = _panelmalen(side(med_notater, "/"))
        start = panelet.index('data-notatkort="BRFE"')
        assert "slett-linje" not in panelet[start : panelet.index('class="notatknapper"', start)]
        s = side(med_notater, "/aksje/BRFE")
        start = s.index('id="notatkort-BRFE"')
        assert "slett-linje" not in s[start : s.index('class="notatknapper"', start)]

    def test_slett_linja_virker_ikke_naar_aksjen_er_tatt_ut(self, med_notater):
        """Ville feilet hvis en POST fra en gammel side slettet linja for en
        aksje som er tatt ut, så «Angre» ikke kunne sette den tilbake.
        Gjennomgangen 14.12 (BL6): svaret er 400, ikke en stille vei tilbake
        til kortet, som for en id som ikke er et tall; ingen ny tekst."""
        _kort, linje = _linja(med_notater)
        _ta_ut("BRFE")
        foer = _linjene(med_notater)
        svar = med_notater.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje), "vis": "min-liste"})
        assert svar.status_code == 400
        assert _linjene(med_notater) == foer

    def test_angre_som_feiler_sier_fra(self, med_notater):
        """Ville feilet hvis «Angre» som ikke kan sette linja inn (aksjen er
        tatt ut etter slettingen), ga en side uten melding, som før
        (angre_linje så bort fra None fra sett_inn_linje)."""
        _kort, linje = _linja(med_notater)
        adresse = med_notater.post(
            "/aksje/BRFE/notat/linje/slett", data={"linje": str(linje), "vis": "min-liste"}
        ).headers["Location"]
        s = side(med_notater, adresse)
        angre = re.search(r'<form class="angre-linje".*?</form>', s, re.S).group()
        felt = dict(re.findall(r'<input type="hidden" name="(\w+)" value="([^"]*)">', angre))
        _ta_ut("BRFE")
        etter = med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt)
        assert etter.status_code == 303
        s = side(med_notater, etter.headers["Location"])
        start = s.index('id="notatkort-BRFE"')
        kort = s[start : s.index('class="notatknapper"', start)]
        assert "Linja kunne ikke settes tilbake." in synlig(kort)
        assert "er slettet." not in synlig(kort)
        assert 'class="angre-linje"' not in kort

    def _angre_felt(self, k) -> dict:
        """Feltene i skjemaet «Angre» etter «Slett linja» for linja i BRFE."""
        _kort, linje = _linja(k)
        adresse = k.post("/aksje/BRFE/notat/linje/slett", data={"linje": str(linje), "vis": "min-liste"}).headers[
            "Location"
        ]
        angre = re.search(r'<form class="angre-linje".*?</form>', side(k, adresse), re.S).group()
        return dict(re.findall(r'<input type="hidden" name="(\w+)" value="([^"]*)">', angre))

    def test_to_trykk_paa_angre_som_feiler(self, med_notater):
        """Gjennomgangen 14.12 (ECH3): ville feilet hvis det andre trykket på
        «Angre» (dobbeltklikk) ga en side uten melding, som før, fordi
        nøkkelen var tatt ut av minnet ved det første."""
        felt = self._angre_felt(med_notater)
        _ta_ut("BRFE")
        med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt)
        andre = med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt)
        assert andre.status_code == 303 and "slettet=" in andre.headers["Location"], andre.headers["Location"]
        s = side(med_notater, andre.headers["Location"])
        start = s.index('id="notatkort-BRFE"')
        assert "Linja kunne ikke settes tilbake." in synlig(s[start : s.index('class="notatknapper"', start)])

    def test_meldingen_bare_for_aksjen_og_dagen(self, med_notater):
        """Gjennomgangen 14.12 (TH3): ville feilet hvis meldingen sto med
        nøkkelen fra en «Angre» som feilet, men en annen dag eller en annen
        aksje med kort (KVST) i adressen, så kontrollen mot ANGRE_FEILET bare
        så på nøkkelen. Den riktige adressen gir meldingen."""
        felt = self._angre_felt(med_notater)
        _ta_ut("BRFE")
        adresse = med_notater.post("/aksje/BRFE/notat/linje/angre", data=felt).headers["Location"]
        assert "slettet=BRFE,2026-10-01," in adresse, adresse
        assert "Linja kunne ikke settes tilbake." in synlig(side(med_notater, adresse))
        for feil in ("slettet=BRFE,2026-10-02,", "slettet=KVST,2026-10-01,"):
            s = side(med_notater, adresse.replace("slettet=BRFE,2026-10-01,", feil))
            assert "kunne ikke settes tilbake" not in synlig(s), feil

    def test_meldingen_ikke_av_adressen_alene(self, med_notater):
        """Ville feilet hvis adressen alene, uten en «Angre» som feilet, ga
        meldingen (som GT6 og BL9). Et vern: består også før rettingen, som
        den røde kjøringen 13.12 kl. 23:53 viste."""
        _linja(med_notater)
        s = side(med_notater, "/min-liste?slettet=BRFE,2026-10-01,0123456789abcdef#notatkort-BRFE")
        assert "kunne ikke settes tilbake" not in synlig(s)


class TestAK6IngenMigrering:
    def test_ingen_ny_migrasjon(self):
        """Ville feilet med en ny fil i src/migrasjoner/ etter 0017."""
        filene = sorted(p.name for p in (SRC / "migrasjoner").glob("*.sql"))
        assert filene[-1].startswith("0017_"), filene

    def test_rutene_staar_i_listene(self):
        """Ville feilet hvis en ny rute manglet i _RUTER_MED_BASE eller
        _SKRIVERE."""
        for rute in ("slett_linje", "angre_linje"):
            assert rute in app_modul._RUTER_MED_BASE and rute in app_modul._SKRIVERE, rute


# --- B7. Linja ved «Lagre og følg med» (AK7) ---------------------------------

# Gjennomgangen 13.12 (BL13): «» som ellers i appen, ikke “”.
LAGRE_OG_FOELG = "«Lagre og følg med» lagrer notatet og legger aksjen i Min liste ★."


class TestAK7LinjaVedKnappen:
    """AK7: linja rett under knappene, bare der «Lagre og følg med» står."""

    def test_aksjesiden_uten_stjerne(self, versjon):
        """Ville feilet uten linja (HVDO har ikke stjerne og ikke kort)."""
        s = side(versjon, "/aksje/HVDO")
        skjema = re.search(r'<form class="nytt-notat".*?</form>', s, re.S).group()
        assert "Lagre og følg med</button>" in skjema
        assert skjema.count(LAGRE_OG_FOELG) == 1
        assert skjema.index("</div>", skjema.index('class="notatknapper"')) < skjema.index(LAGRE_OG_FOELG)

    def test_ikke_med_stjerne(self, versjon):
        """Ville feilet med linja der knappen ikke står (KVST har stjerne og
        kort; NLYS har stjerne)."""
        for symbol in ("KVST", "NLYS"):
            s = side(versjon, f"/aksje/{symbol}")
            assert ("Lagre og følg med</button>" in s) == (LAGRE_OG_FOELG in s), symbol

    def test_panelet(self, versjon):
        """Ville feilet uten linja i panelet med aksjen valgt i en liste."""
        s = side(versjon, "/")
        mal = s[s.index('<template id="notatpanel-mal">') : s.index("</template>", s.index("notatpanel-mal"))]
        assert mal.count("Lagre og følg med</button>") == mal.count(LAGRE_OG_FOELG) >= 1

    def test_ingen_raadsord(self):
        assert raadene(LAGRE_OG_FOELG) == []


# --- C. Bunnteksten ----------------------------------------------------------


class TestAK8Bunnteksten:
    @pytest.mark.parametrize("adresse", ["/", "/min-liste", "/boersometer", "/aksje/BRFE", "/folg", "/innstillinger"])
    def test_ingen_side_har_linja(self, versjon, adresse):
        """Ville feilet med «Versjon 1 er ferdig.» nederst, som før."""
        s = side(versjon, adresse)
        assert "Versjon 1 er ferdig." not in s and 'class="under-arbeid"' not in s
        assert '<footer class="bunnlinje">' not in s

    def test_konstantene_er_borte(self):
        """Ville feilet med UNDER_ARBEID i koden."""
        for fil in [*SRC.rglob("*.py"), *MALENE.rglob("*.html"), SRC / "static" / "stil.css"]:
            innhold = fil.read_text(encoding="utf-8")
            for navn in ("UNDER_ARBEID", "under_arbeid", "under-arbeid", "bunnlinje"):
                assert navn not in innhold, (fil.name, navn)


# --- C2. Bunnteksten på alle adressene (AK8, funnet 12.12 kl. 18:01) -------


def _adressene(k) -> list[str]:
    """Alle GET-adressene i app.url_map, med symbolet fylt inn av den første
    aksjen i tabellen, og valgene på oversikten, i Min liste og på dagene."""
    symbol = re.search(r'href="/aksje/([^"?#]+)', side(k, "/")).group(1)
    ut = []
    for regel in app_modul.app.url_map.iter_rules():
        if "GET" not in regel.methods or regel.rule.startswith("/static"):
            continue
        ut.append(regel.rule.replace("<symbol>", symbol))
    ut += [
        "/?vis=min",
        "/?periode=1-uke",
        "/?sorter=kurs&orden=stigende",
        "/min-liste?vis=alle",
        f"/aksje/{symbol}?dag=2026-10-01",
        "/boersometer?dag=2026-10-01",
        "/finnes-ikke",
        "/notat",
    ]
    return ut


# Gjennomgangen 13.12 (TH9): adressene som ikke gir 200, i hver versjon. En
# ny adresse som gir noe annet enn 200, eller en av disse som endrer svar,
# må føres her.
IKKE_200 = {
    "demo": {"/ferdig-liste": 404, "/finnes-ikke": 404, "/notat": 405},
    "ekte": {"/ferdig-liste": 404, "/finnes-ikke": 404, "/notat": 405, "/eodhd-demo": 404, "/investorside/": 404},
}


def _ventet(adresse: str) -> int:
    """Statusen adressen skal gi i versjonen som kjører (TH9)."""
    for start, status in IKKE_200["demo" if _er_demo() else "ekte"].items():
        if adresse == start or (start.endswith("/") and adresse.startswith(start)):
            return status
    return 200


class TestAK8BunntekstenPaaAlleAdressene:
    """Funnet 12.12 kl. 18:01: «Versjon 1 er ferdig.» sto også nederst på
    «eodhd.com i demoen». Testen går gjennom alle adressene, også de nye som
    kommer i app.url_map, i demoen og i den ekte versjonen med testbase."""

    def test_ingen_adresse_har_teksten(self, versjon):
        """Ville feilet på main før 8.44, der _ramme.html hadde bunnlinja."""
        adressene = _adressene(versjon)
        assert "/eodhd-demo" in adressene and "/innstillinger" in adressene
        for adresse in adressene:
            svar = versjon.get(adresse)
            assert svar.status_code == _ventet(adresse), (adresse, svar.status_code)
            assert "Versjon 1 er ferdig" not in svar.get_data(as_text=True), adresse

    def test_siden_som_spoer_foer_sletting(self, versjon):
        """Ville feilet hvis siden «Er du sikker?» for et notat hadde linja."""
        symbol = re.search(r'href="/aksje/([^"?#]+)', side(versjon, "/")).group(1)
        svar = versjon.post(f"/aksje/{symbol}/notat/slett", data={"id": "1"})
        assert "Versjon 1 er ferdig" not in svar.get_data(as_text=True)

    def test_basefeilen(self, versjon, monkeypatch):
        """Ville feilet hvis siden med basefeil (503) hadde linja."""

        def feiler(*_a, **_k):
            raise sqlite3.OperationalError("database is locked")

        monkeypatch.setattr(app_modul, "hent_leser", feiler)
        svar = versjon.get("/")
        assert svar.status_code == 503
        assert "Versjon 1 er ferdig" not in svar.get_data(as_text=True)

    def test_ingen_mal_eller_kode_har_teksten(self):
        """Ville feilet hvis teksten sto igjen i en mal eller i app.py."""
        for fil in [*MALENE.glob("*.html"), Path(app_modul.__file__)]:
            linjene = [
                linja for linja in fil.read_text(encoding="utf-8").splitlines() if "Versjon 1 er ferdig" in linja
            ]
            assert all(linja.lstrip().startswith("#") for linja in linjene), fil


# --- D. «Børsdagen kort fortalt» -------------------------------------------


@pytest.fixture
def ki_klient(monkeypatch):
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 12, 31, 12, 0).astimezone())
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _delen(s: str) -> str:
    i = s.index('id="boersdagen-kort-fortalt"')
    return s[i : s.index("</section>", i)]


def _rad(tekst, besto, grunnlag, grunn=None):
    skriv_kirad(
        KIRad(
            emne=Emne.dagen(FREDAG),
            grunnlag=grunnlag,
            regelen="r",
            tekst=tekst,
            besto=besto,
            grunn=grunn if grunn else (None if besto else "1: tallet"),
            promptversjon=DAGSPROMPTVERSJON,
            tjeneste="lokal",
            modell="gemma4:e4b",
        )
    )


def _grunnene() -> tuple[str, str, str, str]:
    """Setningene, lest når testen kjører, så de andre testene i fila kan
    kjøres mot koden fra før."""
    return (
        ki_visning.DAGEN_MODELLEN_FEILET,
        ki_visning.DAGEN_BESTO_IKKE,
        ki_visning.DAGEN_STEMMER_IKKE,
        ki_visning.DAGEN_STOPPET_AV_VAKTEN,
    )


class TestAK9Grunnene:
    """AK9 og AK10: én setning per grunn (svaret kl. 18:12, og kl. 18:40 på
    spørsmål 10)."""

    def test_konstantene(self):
        """Ville feilet uten setningene (ImportError før byggingen)."""
        DAGEN_MODELLEN_FEILET, DAGEN_BESTO_IKKE, DAGEN_STEMMER_IKKE, DAGEN_STOPPET_AV_VAKTEN = _grunnene()
        assert DAGEN_MODELLEN_FEILET == "Dagen er uten KI-tekst: modellen ga ingen tekst da hentingen gikk."
        assert DAGEN_BESTO_IKKE == "Dagen er uten KI-tekst: teksten sa mer enn grunnlaget, og ble ikke vist."
        assert DAGEN_STEMMER_IKKE == "Dagen er uten KI-tekst: grunnlaget er endret etter at teksten ble laget."
        assert DAGEN_STOPPET_AV_VAKTEN == (
            "Dagen er uten KI-tekst: teksten ble stoppet, fordi den kunne leses som et råd."
        )

    def test_ingen_lover_ny_tekst(self):
        """AK10 (FR-604): ville feilet med «på nytt», «senere», «igjen» eller
        «kommer» i en av setningene."""
        DAGEN_MODELLEN_FEILET, DAGEN_BESTO_IKKE, DAGEN_STEMMER_IKKE, DAGEN_STOPPET_AV_VAKTEN = _grunnene()
        for s in (DAGEN_MODELLEN_FEILET, DAGEN_BESTO_IKKE, DAGEN_STEMMER_IKKE, DAGEN_STOPPET_AV_VAKTEN):
            assert not re.search(r"på nytt|senere|igjen|kommer", s), s

    def test_bygg_dagsvisning_gir_grunnen(self):
        """Ville feilet hvis dagsvisningen ikke sa grunnen."""
        DAGEN_MODELLEN_FEILET, DAGEN_BESTO_IKKE, DAGEN_STEMMER_IKKE, DAGEN_STOPPET_AV_VAKTEN = _grunnene()
        g = grunnlaget()

        def rad(**felt):
            standard = dict(
                emne=Emne.dagen(FREDAG),
                grunnlag=g,
                regelen="r",
                tekst=TEKSTEN,
                besto=True,
                grunn=None,
                promptversjon=DAGSPROMPTVERSJON,
                tjeneste="lokal",
                modell="m",
            )
            standard.update(felt)
            return KIRad(**standard)

        assert bygg_dagsvisning(rad(tekst=None, besto=False, grunn="modellen"), g).grunn == DAGEN_MODELLEN_FEILET
        assert bygg_dagsvisning(rad(besto=False, grunn="1: tallet"), g).grunn == DAGEN_BESTO_IKKE
        assert bygg_dagsvisning(rad(), {**g, "aksjer": 99}).grunn == DAGEN_STEMMER_IKKE
        assert bygg_dagsvisning(rad(tekst="Kjøp nå."), g).grunn == DAGEN_STOPPET_AV_VAKTEN
        # En rad for en aksje gjelder ikke dagen, og ingen rad gir ingen grunn.
        assert bygg_dagsvisning(rad(emne=Emne.aksje("AAA", FREDAG)), g).grunn is None
        assert bygg_dagsvisning(None, g).grunn is None
        assert bygg_dagsvisning(rad(), g).vist

    def _side(self, k):
        return _delen(side(k, "/"))

    def test_ti_tolv_tilfellet(self, ki_klient):
        """10.12: teksten besto ikke, og modellen feilet ikke. Ville feilet
        med «Dagen er uten KI-tekst.» uten grunn, som før."""
        DAGEN_MODELLEN_FEILET, DAGEN_BESTO_IKKE, DAGEN_STEMMER_IKKE, DAGEN_STOPPET_AV_VAKTEN = _grunnene()
        forsiden_med(TEKSTEN, besto=False)
        d = self._side(ki_klient)
        assert DAGEN_BESTO_IKKE in d and TEKSTEN not in d

    def test_modellen_feilet(self, ki_klient):
        DAGEN_MODELLEN_FEILET, DAGEN_BESTO_IKKE, DAGEN_STEMMER_IKKE, DAGEN_STOPPET_AV_VAKTEN = _grunnene()
        g = forsiden_med(None)
        _rad(None, False, g, grunn="modellen svarte ikke")
        assert DAGEN_MODELLEN_FEILET in self._side(ki_klient)

    def test_grunnlaget_stemmer_ikke(self, ki_klient):
        DAGEN_MODELLEN_FEILET, DAGEN_BESTO_IKKE, DAGEN_STEMMER_IKKE, DAGEN_STOPPET_AV_VAKTEN = _grunnene()
        g = forsiden_med(None)
        _rad(TEKSTEN, True, {**g, "skilte_seg_ut": 2, "skilte_seg_ut_positiv": 2})
        assert DAGEN_STEMMER_IKKE in self._side(ki_klient)

    def test_vakta(self, ki_klient):
        DAGEN_MODELLEN_FEILET, DAGEN_BESTO_IKKE, DAGEN_STEMMER_IKKE, DAGEN_STOPPET_AV_VAKTEN = _grunnene()
        g = forsiden_med(None)
        _rad("1 skilte seg ut: du bør kjøpe.", True, g)
        assert DAGEN_STOPPET_AV_VAKTEN in self._side(ki_klient)

    def test_uten_rad_som_foer(self, ki_klient):
        """Vern: en dag uten rad har setningene fra før (besto før)."""
        DAGEN_MODELLEN_FEILET, DAGEN_BESTO_IKKE, DAGEN_STEMMER_IKKE, DAGEN_STOPPET_AV_VAKTEN = _grunnene()
        forsiden_med(None)
        d = self._side(ki_klient)
        assert "Dagen er uten KI-tekst" in d
        for s in (DAGEN_MODELLEN_FEILET, DAGEN_BESTO_IKKE, DAGEN_STEMMER_IKKE, DAGEN_STOPPET_AV_VAKTEN):
            assert s not in d

    def test_hjelpen_har_eksempelet(self):
        """T20: docs/hjelp.md sier at grunnen står når den er kjent."""
        DAGEN_MODELLEN_FEILET, DAGEN_BESTO_IKKE, DAGEN_STEMMER_IKKE, DAGEN_STOPPET_AV_VAKTEN = _grunnene()
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert DAGEN_BESTO_IKKE in hjelp and DAGEN_UTEN in hjelp


# --- F. «Alle» og «Min liste» ----------------------------------------------


class TestAK19Ankeret:
    @pytest.mark.parametrize("adresse", ["/", "/?vis=min", "/min-liste", "/min-liste?vis=alle"])
    def test_knappene_lander_paa_perioden(self, versjon, adresse):
        """Ville feilet med #aksjetoppen på «Alle» og «Min liste», som før."""
        s = side(versjon, adresse)
        nav = re.search(r'<nav class="visvalg".*?</nav>', s, re.S).group()
        lenkene = re.findall(r'<a class="visknapp" href="([^"]+)"', nav)
        assert len(lenkene) == 2 and all(lenke.endswith("#perioden") for lenke in lenkene), lenkene

    def test_tom_min_liste_lander_ved_aksjetoppen(self, versjon):
        """Gjennomgangen 13.12 (ECH9): uten aksjer i Min liste står ikke
        perioden der, så «Min liste» lander ved #aksjetoppen, som står. Ville
        feilet med #perioden, som ikke finnes på siden. «Alle» lander på
        perioden som før."""
        for symbol in ("BRFE", "KVST", "NLYS", "LSTF", "SGNT"):
            versjon.post("/min-liste/merk", data={"symbol": symbol, "til": "fjern", "tilbake": "/"})
        tom = side(versjon, "/min-liste")
        assert 'Min liste <span class="antall">0</span>' in tom
        assert 'id="perioden"' not in tom and 'id="aksjetoppen"' in tom
        for adresse in ("/min-liste", "/min-liste?vis=alle"):
            nav = re.search(r'<nav class="visvalg".*?</nav>', side(versjon, adresse), re.S).group()
            alle, min_liste = re.findall(r'<a class="visknapp" href="([^"]+)"', nav)
            assert alle.endswith("#perioden") and min_liste.endswith("#aksjetoppen"), (adresse, alle, min_liste)
        assert 'id="perioden"' in side(versjon, "/min-liste?vis=alle")

    def test_sorteringen_som_foer(self, versjon):
        """Vern (spørsmål 12): sorteringen lander ved «Aksjene» (besto før)."""
        s = side(versjon, "/")
        assert all(h.endswith("#aksjetoppen") for h in re.findall(r'<a class="sorter[^"]*" href="([^"]+)"', s))


# --- Hjelpen og ZIP-en (AK31) ------------------------------------------------


class TestAK31ZipKopien:
    def test_setningen_under_overskriften(self):
        """Ville feilet uten setningen om ZIP-kopien under «Mappa finnes fra
        før.»."""
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        delen = hjelp.split("### Mappa finnes fra før.", 1)[1].split("\n## ", 1)[0].split("\n### ", 1)[0]
        assert re.search(r"ZIP har versjonen fra den dagen den ble lastet ned[^.]*ny ZIP", delen), delen


# --- AK32: lenken til siste børsdag i demoen ----------------------------------


class TestAK32LenkenISiden:
    def test_lenken_paa_en_eldre_dag(self, klient):  # noqa: F811
        """Ville feilet uten lenken etter setningen i demoen."""
        s = side(klient, "/aksje/KVST?periode=velg&dag=2026-10-08")
        uten = re.search(r'<p class="uten">(.*?)</p>', s[s.index("Signalet forklart") :], re.S).group(1)
        assert uten.startswith("Ingen KI-tekst for denne dagen: demoen har KI-tekst bare for siste børsdag.")
        lenke = re.search(r'<a href="([^"]+)">Se KI-teksten for fredag 09.10 ›</a>', uten)
        assert lenke and lenke.group(1).split("#")[0] == "/aksje/KVST", uten

    def test_ikke_paa_siste_boersdag_eller_i_den_ekte(self, klient, ekte):  # noqa: F811
        assert "Se KI-teksten for" not in side(klient, "/aksje/KVST")
        assert "Se KI-teksten for" not in side(ekte, "/aksje/KVST?periode=velg&dag=2026-10-08")


# --- AK33, AK36 og AK37: kalenderen -------------------------------------------

# Gruppens svar 13.12 kl. 11:30 (rådet anbefalte det): den kortere teksten,
# så steg 18 i omvisningen ikke mister en ring ved 1366 × 768, og de tre
# grunnene fra parentesen står i docs/hjelp.md. Svaret 13.12 kl. 12:38: tekst
# F, og «med regelen slik den er nå» står også i docs/hjelp.md.
I_ETTERTID = (
    "Stiplet ramme og «i ettertid»: appen skrev ingen vurdering den kvelden, så signalet er regnet senere "
    "fra kursene. Ingen KI-tekst."
)


class TestAK33IEttertid:
    def test_forklaringen_over_kalenderen(self, versjon):
        """Ville feilet med «… ble regnet ut senere fra kursene, ikke samme
        kveld.» som før (svaret kl. 20:46)."""
        s = side(versjon, "/aksje/BRFE")
        forklaring = re.search(r'<ul class="dagforklaring".*?</ul>', s, re.S).group()
        assert I_ETTERTID in tekst(forklaring)

    def test_de_tre_grunnene_staar_i_hjelpen(self, versjon):
        """Svaret 13.12 kl. 11:30. Ville feilet med parentesen i raden over
        kalenderen, som før, eller uten de tre grunnene i docs/hjelp.md."""
        grunnene = "før appen begynte å hente, før aksjen kom med i lista, eller en kveld uten henting"
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert grunnene in hjelp
        assert grunnene not in tekst(side(versjon, "/aksje/BRFE"))

    def test_regelen_staar_i_hjelpen(self, versjon):
        """Svaret 13.12 kl. 12:38. Ville feilet med «med regelen slik den er
        nå» i raden over kalenderen, som i d3cb6639, eller uten den i
        docs/hjelp.md."""
        regelen = "med regelen slik den er nå"
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert regelen in hjelp
        assert regelen not in tekst(side(versjon, "/aksje/BRFE"))

    def test_hjelpen_sier_grunnen(self):
        """Ville feilet uten grunnen i hjelpen bak ?, eller over 50 ord, også
        med ordene i merket «3 av 3»."""
        from hjelpetekster import hjelpetekster

        h = hjelpetekster()["historikken"]
        hele = f"{h.tittel} {h.tekst}"
        assert "fordi appen ikke hentet den kvelden" in hele
        # Med ordene i merket, som testen fra 8.26 (VG4) teller.
        assert len(re.findall(r"\w+", hele)) <= 50


class TestAK36DenGuleStreken:
    """AK36 (svaret 12.12 kl. 13:16): forklaringen og regelen som tegner
    streken stemmer, og antallet i linja over er antallet streker."""

    def test_forklaringen_og_strekene(self, versjon):
        """Ville feilet hvis kalenderen tegnet streken ved 2 av 3, eller
        tallet i linja over var et annet enn strekene i månedene."""
        import historikk

        forside = side(versjon, "/aksje/BRFE")
        assert "Gul strek i kanten: 3 av 3 den dagen." in tekst(forside)
        linja = re.search(r'<p class="alle-sjekkene-aaret">.*?</p>', forside, re.S).group()
        treff = re.search(r"(\d+) ganger siden (\d\d)\.(\d\d)", tekst(linja))
        antall = int(treff.group(1))
        fra = date(2026, int(treff.group(3)), int(treff.group(2)))
        streker = 0
        maaned = date(fra.year, fra.month, 1)
        while maaned <= date(2026, 10, 1):
            s = side(versjon, f"/aksje/BRFE?maaned={maaned:%Y-%m}")
            kalender = s[s.index('class="dagforklaring"') :]
            dager = re.findall(r'<li class="dag([^"]*)">(.*?)</li>', kalender, re.S)
            for klasser, innhold in dager:
                if " alle" in klasser:
                    streker += 1
                    assert "3 av 3" in tekst(innhold), innhold
                elif "av 3" in tekst(innhold):
                    assert "3 av 3" not in tekst(innhold)
            maaned = date(maaned.year + (maaned.month == 12), maaned.month % 12 + 1, 1)
        assert streker == antall, (streker, antall)
        assert historikk


# --- AK37: «av dem i ettertid» ------------------------------------------------


class TestAK37AvDemIEttertid:
    def test_av_dem(self, versjon):
        """Ville feilet med «, 6 i ettertid.» som før."""
        s = tekst(re.search(r'<p class="alle-sjekkene-aaret">.*?</p>', side(versjon, "/aksje/BRFE"), re.S).group())
        assert re.search(r", \d+ av dem i ettertid\.$", s), s

    def test_malen(self):
        mal = (MALENE / "aksje.html").read_text(encoding="utf-8")
        assert "{{ alle_sjekkene.ettertid }} av dem i ettertid" in mal
        assert "{{ alle_sjekkene.ettertid }} i ettertid" not in mal


# --- AK42: linja om Min liste ------------------------------------------------


class TestAK42LinjaOmMinListe:
    def test_disse(self):
        """Ville feilet med «I Min liste skilte» og «seg ut.» under, som før."""
        ml = min_liste_oppsett("I Min liste skilte A (3 av 3, positiv) og B (2 av 3, negativ) seg ut.")
        assert ml.tekst == "I Min liste skilte disse seg ut:" and not ml.slutt.strip()

    def test_denne(self):
        ml = min_liste_oppsett("I Min liste skilte A (3 av 3, positiv) seg ut.")
        assert ml.tekst == "I Min liste skilte denne seg ut:" and not ml.slutt.strip()

    def test_en_og_en_annen_er_disse(self):
        """Gjennomgangen 13.12 (TH7): én aksje og «1 annen» er to, så
        «disse». Ville feilet med «denne», eller uten oppsett (None)."""
        ml = min_liste_oppsett("I Min liste skilte A (3 av 3, positiv) og 1 annen seg ut.")
        assert ml is not None
        assert ml.tekst == "I Min liste skilte disse seg ut:"

    def test_siden(self, klient):  # noqa: F811
        """Ville feilet med «seg ut.» etter radene i demoen."""
        s = side(klient, "/")
        linja = re.search(r'<div class="min-liste-linje">.*?</div>', s, re.S).group()
        assert re.match(r"I Min liste skilte (disse|denne) seg ut:", tekst(linja)), tekst(linja)
        assert "seg ut." not in tekst(linja)
        assert "Skrevet av appen." in linja


# --- AK44: omvisningen åpner seg selv tre ganger ------------------------------


def _node(uttrykk: str):
    kode = f"const o = require({json.dumps(str(SKRIPTET))}); console.log(JSON.stringify({uttrykk}));"
    svar = subprocess.run([NODE, "-e", kode], capture_output=True, text=True, timeout=60)
    assert svar.returncode == 0, svar.stderr
    return json.loads(svar.stdout)


@pytest.mark.skipif(NODE is None, reason="Node finnes ikke på maskinen")
class TestAK44TreGanger:
    """AK44 (gruppens svar 12.12 kl. 17:55): omvisningen åpner seg selv de tre
    første gangene oversikten åpnes, talt hver for seg i demoen og den ekte
    versjonen. «Lukk» eller siste steg stopper det."""

    def test_gang_1_2_og_3_men_ikke_4(self):
        """Ville feilet hvis den åpnet seg bare første gang, som før, eller
        også fjerde gang."""
        gangene = _node(
            "(() => { let v = null; const ut = []; for (let i = 0; i < 5; i++) {"
            " const aapner = o.skalAapneSelv('oversikt', v, false); ut.push(aapner);"
            " if (aapner) v = o.etterAapning(v); } return ut; })()"
        )
        assert gangene == [True, True, True, False, False]

    def test_ikke_etter_lukk(self):
        """Ville feilet hvis «Lukk» eller siste steg ikke stoppet den."""
        assert _node("o.skalAapneSelv('oversikt', o.LUKKET, false)") is False
        assert _node("o.skalAapneSelv('oversikt', o.etterAapning(null), false)") is True

    def test_bare_paa_oversikten_og_ikke_i_gang(self):
        assert _node("o.skalAapneSelv('aksje', null, false)") is False
        assert _node("o.skalAapneSelv('oversikt', null, true)") is False

    def test_demoen_og_den_ekte_telles_hver_for_seg(self):
        """Ville feilet hvis demoen og den ekte versjonen delte nøkkelen, som
        «ose-omvisning-vist» før (127.0.0.1:8000 for begge)."""
        demo_, ekte_ = _node("[o.vistNoekkel('demo'), o.vistNoekkel('ekte')]")
        assert demo_ != ekte_ and "ose-omvisning-vist" not in (demo_, ekte_)

    def test_siden_sier_versjonen(self, versjon, request):
        """Ville feilet hvis skriptet ikke kunne se om siden er demoen. Én
        versjon per kjøring, fordi klient og ekte setter miljøet hver for seg."""
        navn = request.node.callspec.params["versjon"]
        assert f'data-versjon="{navn}"' in side(versjon, "/")

    def test_lukk_og_siste_steg_skriver_lukket(self):
        """Ville feilet hvis «Lukk», Esc eller siste steg ikke husket at
        omvisningen ikke skal åpne seg selv igjen."""
        kode = SKRIPTET.read_text(encoding="utf-8")
        assert 'knapp("Lukk", "omvisning-lukk", lukket)' in kode
        assert 'if (lov.ferdig) skriv("localStorage", vist, O.LUKKET);' in kode
        assert 'skriv("localStorage", O.VIST' not in kode


# --- AK45: linja om nøkkelen over kortene i demoen ----------------------------

AK45_LINJA = "Slik kommer du i gang i den ekte versjonen. Demoen trenger ingen nøkkel."


def _kom_i_gang(k) -> str:
    s = side(k, "/min-liste")
    start = s.index('id="egen-liste-tittel"')
    return s[start : s.index("</ol>", s.index('<ol class="stegkort">', start)) + 5]


class TestAK45LinjaOverKortene:
    """AK45 (gruppens svar 12.12 kl. 18:03): i demoen står «✓ Slik kommer du i
    gang i den ekte versjonen. Demoen trenger ingen nøkkel.» over de tre
    kortene, og ikke nederst i kort 2. Den ekte versjonen er som før."""

    def test_en_gang_over_kortene_i_demoen(self, klient):  # noqa: F811
        """Ville feilet med linja nederst i kort 2, som før."""
        s = side(klient, "/min-liste")
        assert s.count(AK45_LINJA) == 1
        delen = _kom_i_gang(klient)
        foer, _, kortene = delen.partition('<ol class="stegkort">')
        assert AK45_LINJA in tekst(foer) and "Demoen trenger ingen nøkkel" not in kortene
        assert '<span class="noekkelstatus virker"><span class="hake" aria-hidden="true">✓</span> ' + AK45_LINJA in foer

    def test_ikke_i_den_ekte_versjonen(self, ekte):  # noqa: F811
        """Ville feilet hvis linja sto i den ekte versjonen."""
        s = side(ekte, "/min-liste")
        assert "Demoen trenger ingen nøkkel" not in s and "Slik kommer du i gang i den ekte" not in s

    def test_ingen_raadsord(self):
        assert not raadene(AK45_LINJA)


# --- AK46: hjelpen ved «Følg en aksje» ----------------------------------------


class TestAK46HjelpenVedFoelg:
    """AK46 (gruppens svar 12.12 kl. 19:00): en faktasetning om aksjer som er
    nye på børsen eller tas av den, og setningene om «Utenfor målingen» slik
    siden og koden gjør det etter 8.43."""

    def test_ny_eller_tatt_av_boersen(self):
        """Ville feilet uten teksten, eller med tallet skrevet for hånd."""
        import hjelpetekster as ht
        from signalberegning import nodvendige_dager

        t = ht.hjelpetekster()["ny_paa_boersen_folg"]
        assert t.tekst == (
            f"En aksje som er ny på børsen, får signal først når den har {nodvendige_dager()} børsdager med "
            "kurser. En aksje som tas av børsen, får ingen nye kurser og blir stående med siste dag."
        )
        assert ("src/signalberegning.py", "def nodvendige_dager(") in t.kilder
        assert not raadene(t.tekst)

    def test_i_vinduet_etter_ikke_maalt(self, versjon):
        """Ville feilet hvis teksten ikke sto i hjelpen bak «?» ved «Følg en
        aksje», etter teksten om aksjer som ikke er målt."""
        import hjelpetekster as ht

        vindu = html.unescape(side(versjon, "/folg").split('id="hjelp-folg"', 1)[1])
        tekstene = ht.hjelpetekster()
        plassene = [vindu.index(tekstene[n].ren) for n in ("ikke_maalt_folg", "ny_paa_boersen_folg")]
        assert plassene == sorted(plassene)

    def test_hjelp_md_har_setningene(self):
        """Ville feilet hvis docs/hjelp.md ikke sa det samme som hjelpen."""
        from signalberegning import nodvendige_dager

        hjelpen = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert (
            f"En aksje som er ny på børsen, får signal først når den har {nodvendige_dager()} børsdager med kurser."
            in hjelpen
        )
        assert "En aksje som tas av børsen, får ingen nye kurser og blir stående med siste dag." in hjelpen


# --- AK47: hjelpetekstene etter rådets lesing ---------------------------------


def _nivaaene() -> dict[str, str]:
    import ferdige_lister

    return dict(ferdige_lister.omsetningsfilter())


class TestAK47Nivaaene:
    """AK47 steg 1 (gruppens svar 12.12 kl. 19:15): hjelpen sier nivåene slik
    «Følg en aksje» viser dem etter 8.43, med navnene fra siden."""

    def test_foelg_en_aksje(self, monkeypatch):
        """Ville feilet med «Under 32 MNOK om dagen merkes …», eller med
        tallene skrevet inn (testen bytter grensene)."""
        import hjelpetekster as ht
        import valg

        assert ht.hjelpetekster()["foelg_en_aksje"].ren.endswith(
            "Aksjene i «10–32 MNOK» og «Under 10 MNOK» merkes «Utenfor målingen»."
        )
        monkeypatch.setattr(valg, "GRENSE_MNOK", 33.0)
        monkeypatch.setattr(valg, "NIVAAGRENSE_MNOK", 11.0)
        assert "«11–33 MNOK» og «Under 11 MNOK»" in ht.hjelpetekster()["foelg_en_aksje"].ren

    def test_ikke_maalt(self):
        """Ville feilet uten navnet på nivået, «Ikke målt ennå»."""
        import ferdige_lister
        import hjelpetekster as ht

        assert ht.hjelpetekster()["ikke_maalt_folg"].ren == (
            f"En aksje i «{_nivaaene()[ferdige_lister.IKKE_MAALT]}» merkes «Utenfor målingen» når den følges, "
            "til omsetningen er målt."
        )

    def test_dine_egne_aksjer(self):
        """Ville feilet uten en tekst om aksjene som ikke er målt ennå, som
        egne_utenfor merker, i vinduet ved «Dine egne aksjer». Teksten fra
        8.42 står som før, så den har høyst 50 ord."""
        import hjelpetekster as ht

        t = ht.hjelpetekster()
        assert t["ikke_maalt_egne"].tekst == (
            "En aksje som ikke er målt ennå, merkes også «Utenfor målingen», til omsetningen er målt."
        )
        assert "Under 32 MNOK om dagen merkes «Utenfor målingen»: kan følges" in t["dine_egne_aksjer"].tekst
        assert len(re.findall(r"\w+", t["dine_egne_aksjer"].tekst)) <= 50

    def test_i_vinduet(self, versjon):
        """Ville feilet hvis vinduet ved «Følg en aksje» hadde den gamle setningen."""
        vindu = html.unescape(side(versjon, "/folg").split('id="hjelp-folg"', 1)[1])
        assert "Aksjene i «10–32 MNOK» og «Under 10 MNOK» merkes «Utenfor målingen»." in vindu
        assert "Under 32 MNOK om dagen merkes" not in vindu

    def test_hjelp_md(self):
        """Ville feilet hvis docs/hjelp.md ikke sa det samme som hjelpen."""
        hjelpen = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert "«Aksjene i «10–32 MNOK» og «Under 10 MNOK» merkes «Utenfor målingen».»" in hjelpen


DEMOORD = re.compile(r"(?i)\bdemo\w*|DEMIX")


@pytest.fixture
def ekte_med_osebx(ekte):  # noqa: F811
    """Den ekte versjonen med testbasen fra 8.37c, der hovedindeksen heter
    OSEBX som i en ekte base. Testbasen er laget av demoens kurser, så
    indeksen het DEMIX der, og navnet kom fra dataene, ikke fra en tekst."""
    tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
    try:
        for tabell in ("indeks", "indeksserie"):
            tilkobling.execute(f"UPDATE {tabell} SET symbol = 'OSEBX' WHERE symbol = 'DEMIX'")
        tilkobling.commit()
    finally:
        tilkobling.close()
    return ekte


class TestAK47DemoordIDenEkte:
    """AK47 steg 2 (gruppens svar 12.12 kl. 19:15): setningene som bare
    gjelder demoen, vises bare i demoen."""

    def test_tekstene(self):
        """Ville feilet med setningene om demoen i tekstene begge versjonene viser."""
        import hjelpetekster as ht

        t = ht.hjelpetekster()
        assert t["hovedindeksnavnet"].tekst == "OSEBX er hovedindeksen på Oslo Børs."
        assert t["hovedindeksnavnet_demo"].tekst == "I demoen heter den oppdiktede indeksen DEMIX."
        assert "Demoen" not in t["neste_henting"].tekst
        assert t["neste_henting_demo"].tekst == "Demoen henter ikke."

    def test_ingen_side_i_den_ekte_har_demoord(self, ekte_med_osebx):
        """Ville feilet med «DEMIX» ved Hovedindeksen eller «Demoen henter
        ikke.» bak «Oppdatert» i den ekte versjonen. Går gjennom alle
        adressene i app.url_map, som testen fra AK8, med hjelpevinduene.
        Gjennomgangen 13.12 (TH9): hver adresse gir statusen i IKKE_200, også
        sidene med 404 leses, og teksten i span.skjult for skjermleseren er
        med."""
        funn = []
        for adresse in _adressene(ekte_med_osebx):
            svar = ekte_med_osebx.get(adresse)
            assert svar.status_code == _ventet(adresse), (adresse, svar.status_code)
            for treff in DEMOORD.finditer(tekst(svar.get_data(as_text=True))):
                funn.append((adresse, treff[0]))
        assert not funn, funn

    def test_demoen_har_dem(self, klient):  # noqa: F811
        """Ville feilet hvis setningene var borte fra demoen."""
        forsiden = html.unescape(side(klient, "/"))
        vindu = forsiden.split('id="hjelp-hovedindeks"', 1)[1]
        assert "I demoen heter den oppdiktede indeksen DEMIX." in vindu
        assert "Demoen henter ikke." in forsiden.split('id="hjelp-hentet"', 1)[1]

    def test_boerslista(self):
        """Ville feilet med «Nye aksjer kommer med når lista leses på nytt.»"""
        import hjelpetekster as ht
        from boerslista import boerslista_dato

        assert ht.hjelpetekster()["boerslista"].tekst == (
            f"Lista over Oslo Børs er fra {boerslista_dato():%d.%m.%Y}. "
            "Lista leses ikke på nytt av seg selv, så nyere aksjer er ikke med."
        )

    def test_noekkelen(self):
        """Ville feilet med «fordi den aldri rører den»."""
        import hjelpetekster as ht

        assert ht.hjelpetekster()["bytt_noekkel_docker"].tekst.endswith(
            "Siden har ikke noe felt for nøkkelen, fordi appen aldri viser eller lagrer nøkkelen på siden."
        )


# --- AK47S3: de lange innledningene (svaret 12.12 kl. 19:25) ---------------


class TestAK47Steg3Innledningene:
    """AK47 steg 3 (gruppens svar 12.12 kl. 19:25 på S1–S6): kortere
    innledninger, med ordene gruppen valgte. Det som er tatt ut, står i
    docs/hjelp.md."""

    @pytest.mark.parametrize(
        "noekkel, forventet",
        [
            (
                "sjekkene",
                "Hvorfor signalet ble: 3 sjekker, på kursnivå, endring og volum. «Ga» er +1, 0 eller -1, og "
                "«Målt mot» er tallet sjekken ble avgjort av. Sjekkene som slo ut, teller like mye i summen.",
            ),
            (
                "sammenlign_med",
                "Sammenlign siste børsdag med: øverst i hver rad står siste børsdag. Velger du en periode eller "
                "en dag, står en linje under med sluttkursen den dagen, endringen derfra til siste børsdag og "
                "signalet som er lagret. 3 av 3 gjelder siste børsdag.",
            ),
            (
                "selskap",
                "Trykk på et navn for å se sjekkene, tallene bak og kursgrafen. «Selskap» sorterer A til Å, og "
                "et nytt trykk Å til A. Stjernen legger aksjen i Min liste, og et nytt trykk tar den ut.",
            ),
            (
                "perioden_oversikten",
                "Periodene: den første knappen viser siste børsdag, og de andre endringen fra første kurs i "
                "perioden til siste børsdag. En dag du velger i datofeltet, vises med en gang, med signalet som "
                "er lagret for den. Søylene følger valget.",
            ),
            (
                "boersometer_endring",
                "Endring: endringen i sluttkursen fra forrige dag med kurs, eller for perioden du har valgt, "
                "justert for utbytte og splitt. Snitt er snittet for aksjene i bransjen som har kurs, og de "
                "teller like mye.",
            ),
        ],
    )
    def test_ordlyden(self, noekkel, forventet):
        """Ville feilet med den gamle, lengre innledningen."""
        import hjelpetekster as ht

        t = ht.hjelpetekster()[noekkel]
        assert f"{t.tittel} {t.ren}".strip() == forventet
        assert not raadene(t.ren)

    def test_prikken_staar_i_hjelp_md(self):
        """S1: ville feilet hvis setningen om prikken ikke sto i docs/hjelp.md."""
        hjelpen = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert "med prikken mot feltet der sjekken gir 0." in hjelpen

    def test_s6_staar(self):
        """S6: ville feilet hvis tekstene gruppen lot stå, var endret."""
        import hjelpetekster as ht

        t = ht.hjelpetekster()
        assert "aldri kurser, prosenter eller volumer" in t["signalet_forklart"].ren
        assert t["kallene_lista"].ren.endswith("så «Følg en aksje» kan vise den.")


def test_th9_prd_en_sier_det_appen_gjoer_i_fr_109_og_fr_111():
    """Gjennomgangen 14.12 (TH9, lav, bygget som foreslått): ville feilet hvis
    ordene fra M6 og M2 i FR-109 og FR-111 ble tatt ut av prd.md igjen: de tre
    første gangene, til «Lukk», Esc eller siste steg, hver for seg i demoen
    og den ekte versjonen, og «–» for radens egen dag."""
    (prd,) = (ROT / "_bmad-output" / "planning-artifacts").rglob("prd.md")
    tekst = prd.read_text(encoding="utf-8")
    fr_109 = " ".join(tekst.split("#### FR-109", 1)[1].split("#### FR-110", 1)[0].split())
    fr_111 = " ".join(tekst.split("#### FR-111", 1)[1].split("#### FR-112", 1)[0].split())
    for ordene in (
        "De tre første gangene oversikten åpnes uten valg, starter omvisningen av seg selv,",
        "til brukeren trykker «Lukk» eller Esc eller kommer til siste steg.",
        "Gangene telles hver for seg i demoen og i den ekte versjonen",
        "Knappen øverst står fortsatt, og et trykk på den teller ikke.",
    ):
        assert ordene in fr_109, ordene
    for ordene in (
        "og er dagen radens egen dag, står «–».",
        "Er dagen forrige børsdag, og har alle radene siste børsdag, sier linja over tabellen",
    ):
        assert ordene in fr_111, ordene
