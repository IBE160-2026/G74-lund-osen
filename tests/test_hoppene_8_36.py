"""Story 8.36: hoppene lander ved «Aksjene» med knappene synlige.

Etter gruppens funn 05.12 kl. 15:28 og svar kl. 15:30, og funnet kl. 23:21 med
svaret kl. 23:23, slik instruksjonen 06.12 kl. 22:16 gjengir dem: «Alle» og
«Min liste» over tabellen hoppet til selve tabellen, så knappene havnet over
kanten av vinduet. Hoppet lander nå ved overskriften «Aksjene», med knappene
øverst og tabellen rett under, og i Min liste står «Alle / Min liste» rett
over tabellen. Omvisningens steg «Aksjene dine» tar knappene med i ringen.

Testene følger lenkene siden har: adressen leses fra knappen, siden den går
til hentes, og i nettleseren (Edge eller Chrome uten hode, som
test_hjelpefeltet.py) hopper siden til ankeret før stedene måles. Demoen og
den ekte versjonen bygges under tmp_path (regel 22), og ingen test gjør
nettkall (AD-8). Spesifikasjonen er spec-8-36-hoppene.md.
"""

import html as html_modul
import json
import os
import re
from html.parser import HTMLParser
from urllib.parse import urlsplit

import pytest

import app as app_modul
from hjelpetekster import rundturer
from test_ettertid_2_17 import demoen, ekte, stier  # noqa: F401  (fiksturene)
from test_hjelpefeltet import NETTLESER, _kjoer

I_NETTLESER = pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
VERSJONENE = pytest.mark.parametrize("hvilken", ("demoen", "ekte"))
BREDDENE = pytest.mark.parametrize("bredde", (1280, 390))

# Stedet hoppene ved tabellen lander: overskriften «Aksjene» og knappene.
# Konstanten er den stjernen sender til. I index.html står id-en som tekst,
# så testene under feiler hvis de to ikke lenger er like (gjennomgangen, BL4).
ANKERET = app_modul.AKSJETOPPEN
# Delen omvisningens steg «Aksjene dine» peker på, i Min liste.
DELEN = "aksjene-dine"
# Luften over ankeret, som de andre ankrene har (stil.css).
LUFT = 16
# Gjennomgangen (TH4): grensene er satt etter det som er målt etter 8.34, da
# overskriften «Aksjene» mistet tallet og knappene står på samme linje som
# den i begge breddene. Knappene står 17 px fra toppen, tabellen om lag 82 px
# uten linja «Sortert på …» og opptil om lag 135 px med den over to linjer ved
# 390 px. Grensene har luft for én linje til, så testen ikke ryker på en
# skrift som er noen piksler høyere, men fanger at noe nytt kommer mellom.
KNAPPENE_SENEST = 40
TABELLEN_SENEST = {False: 110, True: 170}  # uten og med linja «Sortert på …»
KOLONNEN_SENEST = 260
# Aksjen testene bruker på aksjesiden, og de som merkes i den ekte versjonen.
AKSJEN = {"demoen": "KVST", "ekte": "EQNR"}


def _side(klient, adresse: str) -> str:
    svar = klient.get(adresse)
    assert svar.status_code == 200, adresse
    return svar.get_data(as_text=True)


class _Tre(HTMLParser):
    """Elementene på siden, hver med elementene den står inni."""

    TOMME = frozenset("area base br col embed hr img input link meta source track wbr".split())

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stabel: list[dict] = []
        self.elementer: list[dict] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        el = {
            "tag": tag,
            "id": a.get("id"),
            "klasser": (a.get("class") or "").split(),
            "attr": a,
            "over": list(self.stabel),
            "tekst": "",
        }
        self.elementer.append(el)
        if tag not in self.TOMME:
            self.stabel.append(el)

    def handle_endtag(self, tag):
        for i in range(len(self.stabel) - 1, -1, -1):
            if self.stabel[i]["tag"] == tag:
                del self.stabel[i:]
                return

    def handle_data(self, data):
        for el in self.stabel:
            el["tekst"] += data


def _tre(side: str) -> list[dict]:
    tre = _Tre()
    tre.feed(side)
    return tre.elementer


def _finn(elementene: list[dict], tag: str, klasse: str | None = None) -> list[dict]:
    return [e for e in elementene if e["tag"] == tag and (klasse is None or klasse in e["klasser"])]


def _med_id(elementene: list[dict], id_: str) -> dict:
    treff = [e for e in elementene if e["id"] == id_]
    assert len(treff) == 1, (id_, len(treff))
    return treff[0]


def _inni(el: dict, id_: str) -> bool:
    return any(o["id"] == id_ for o in el["over"])


def _plass(elementene: list[dict], el: dict) -> int:
    return next(i for i, e in enumerate(elementene) if e is el)


def _merk_tre(klient, side_adresse: str = "/") -> list[str]:
    """Merker de tre første aksjene i tabellen på siden, så Min liste har
    rader også med basen til den ekte versjonen, og gir symbolene. En aksje
    som alt er merket, som i demoen, står merket som før."""
    symbolene = re.findall(r'<form id="rad-([A-Z0-9.]+)"', _side(klient, side_adresse))[:3]
    assert len(symbolene) == 3
    for s in symbolene:
        svar = klient.post("/min-liste/merk", data={"symbol": s, "til": "merk", "tilbake": "/"})
        assert svar.status_code == 303, s
    return symbolene


def _visknappene(side: str) -> dict[str, str]:
    """Adressene på «Alle» og «Min liste» over tabellen."""
    knappene = _finn(_tre(side), "a", "visknapp")
    assert len(knappene) == 2, len(knappene)
    return {k["tekst"].split()[0]: k["attr"]["href"] for k in knappene}


class TestAnkrene:
    """AK1, AK3, AK4, AK5 og AK7: hvor lenkene går, og hva som står der."""

    @VERSJONENE
    @pytest.mark.parametrize("adresse", ("/", "/?vis=min", "/?periode=1-uke&sorter=kurs&orden=stigende"))
    def test_alle_og_min_liste_paa_oversikten_gaar_til_overskriften(self, request, hvilken, adresse):
        """AK1. Ville feilet hvis «Alle» eller «Min liste» over tabellen på
        oversikten gikk til tabellen (#aksjene) og ikke til delen med
        overskriften «Aksjene» og knappene, hvis den delen sto etter tabellen,
        eller hvis perioden eller sorteringen falt ut av lenkene."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        side = _side(klient, adresse)
        tre = _tre(side)
        knappene = _visknappene(side)
        assert set(knappene) == {"Alle", "Min"}
        for navn, href in knappene.items():
            deler = urlsplit(href)
            assert deler.fragment == ANKERET, (navn, href)
            assert deler.path == "/"
            assert ("vis=min" in deler.query) == (navn == "Min")
            if "periode" in adresse:
                assert "periode=1-uke" in deler.query and "sorter=kurs&orden=stigende" in deler.query, href
        toppen = _med_id(tre, ANKERET)
        tittel = _finn(tre, "h2", "aksjetittel")
        assert len(tittel) == 1 and tittel[0]["tekst"].split()[0] == "Aksjene"
        assert _inni(tittel[0], ANKERET)
        for k in _finn(tre, "a", "visknapp"):
            assert _inni(k, ANKERET)
        tabellen = _med_id(tre, "aksjene")
        assert "tabellboks" in tabellen["klasser"], "id-en aksjene står fortsatt på tabellen"
        assert _plass(tre, toppen) < _plass(tre, tabellen)
        assert not _inni(tabellen, ANKERET)
        # Gjennomgangen (BL1): id-en står på div.aksjetopp, som i Min liste.
        assert toppen["tag"] == "div" and "aksjetopp" in toppen["klasser"]

    @VERSJONENE
    @pytest.mark.parametrize("adresse", ("/", "/?vis=min", "/min-liste", "/min-liste?vis=alle"))
    def test_sorteringen_og_standard_rekkefoelge_gaar_til_overskriften(self, request, hvilken, adresse):
        """AK3. Ville feilet hvis et kolonnenavn som sorterer, eller «Standard
        rekkefølge», gikk et annet sted enn «Alle» og «Min liste», så siden
        flyttet seg mellom trykkene og linja «Sortert på …» sto over kanten."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        tre = _tre(_side(klient, adresse))
        sorter = _finn(tre, "a", "sorter")
        assert len(sorter) == 5
        for lenke in sorter:
            assert urlsplit(lenke["attr"]["href"]).fragment == ANKERET, lenke["attr"]["href"]
        sortert = _tre(_side(klient, sorter[1]["attr"]["href"].split("#")[0]))
        linja = _finn(sortert, "p", "sortert")
        assert len(linja) == 1
        standard = [e for e in sortert if e["tag"] == "a" and any(o is linja[0] for o in e["over"])]
        assert len(standard) == 1 and standard[0]["tekst"] == "Standard rekkefølge"
        assert urlsplit(standard[0]["attr"]["href"]).fragment == ANKERET
        # Linja står mellom knappene og tabellen, så den synes etter hoppet.
        assert (
            _plass(sortert, _med_id(sortert, ANKERET))
            < _plass(sortert, linja[0])
            < _plass(sortert, _med_id(sortert, "aksjene"))
        )

    @VERSJONENE
    @pytest.mark.parametrize("tilbake", ("/min-liste", "/?vis=min", "/min-liste?periode=1-uke"))
    def test_stjernen_som_tar_raden_bort_sender_til_overskriften(self, request, hvilken, tilbake):
        """AK3. Ville feilet hvis stjernen som tar en rad ut av Min liste,
        sendte til tabellen, så «Alle» og «Min liste» sto over kanten, eller
        hvis stedet den sender til, ikke fantes på siden."""
        klient = request.getfixturevalue(hvilken)
        symbolene = _merk_tre(klient)
        svar = klient.post("/min-liste/merk", data={"symbol": symbolene[0], "til": "fjern", "tilbake": tilbake})
        assert svar.status_code == 303
        deler = urlsplit(svar.headers["Location"])
        assert deler.fragment == ANKERET, svar.headers["Location"]
        _med_id(_tre(_side(klient, tilbake)), ANKERET)

    @VERSJONENE
    def test_stjernen_naar_raden_staar_sender_til_raden(self, request, hvilken):
        """AK8. Ville feilet hvis stjernen på en rad som blir stående, ikke
        lenger sendte til raden, så siden hoppet bort fra stjernen."""
        klient = request.getfixturevalue(hvilken)
        symbolene = _merk_tre(klient)
        for til, tilbake in (("fjern", "/"), ("merk", "/"), ("fjern", "/min-liste?vis=alle")):
            svar = klient.post("/min-liste/merk", data={"symbol": symbolene[1], "til": til, "tilbake": tilbake})
            assert urlsplit(svar.headers["Location"]).fragment == f"rad-{symbolene[1]}"

    @VERSJONENE
    @pytest.mark.parametrize("adresse", ("/min-liste", "/min-liste?vis=alle", "/min-liste?periode=1-uke"))
    def test_i_min_liste_staar_knappene_rett_over_tabellen(self, request, hvilken, adresse):
        """AK4. Ville feilet hvis «Alle / Min liste» i Min liste sto ved
        overskriften øverst (div.listetopp) og ikke rett over tabellen, etter
        periodevalget, hvis lenkene gikk et annet sted enn til knappene, eller
        hvis perioden falt ut av dem."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        side = _side(klient, adresse)
        tre = _tre(side)
        nav = _finn(tre, "nav", "visvalg")
        assert len(nav) == 1
        assert not any("listetopp" in o["klasser"] for o in nav[0]["over"])
        toppen = _med_id(tre, ANKERET)
        assert _inni(nav[0], ANKERET)
        assert "aksjetopp" in toppen["klasser"]
        tittel = _finn(tre, "h2", "aksjetittel")
        assert len(tittel) == 1 and tittel[0]["tekst"].strip() == "Aksjene" and _inni(tittel[0], ANKERET)
        perioden, tabellen = _med_id(tre, "perioden"), _med_id(tre, "aksjene")
        assert _plass(tre, perioden) < _plass(tre, toppen) < _plass(tre, tabellen)
        # Rett over: ingenting annet enn linja «Sortert på …» står mellom.
        mellom = tre[_plass(tre, nav[0]) : _plass(tre, tabellen)]
        assert not [e for e in mellom if e["tag"] in ("h1", "h2", "h3", "section", "table", "form")]
        knappene = _visknappene(side)
        assert urlsplit(knappene["Alle"]).path == "/min-liste" and "vis=alle" in knappene["Alle"]
        assert "vis=" not in knappene["Min"]
        for href in knappene.values():
            assert urlsplit(href).fragment == ANKERET, href
            assert ("periode=1-uke" in href) == ("periode" in adresse)
        assert 'id="visvalget"' not in side and "#visvalget" not in side

    @VERSJONENE
    def test_tallene_paa_knappene_i_min_liste_er_som_foer(self, request, hvilken):
        """AK4. Ville feilet hvis flyttingen endret tallene på knappene: «Alle»
        har antallet aksjer i tabellen med «Alle», og «Min liste» antallet
        merkede."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        side = _side(klient, "/min-liste?vis=alle")
        knappene = {k["tekst"].split()[0]: int(k["tekst"].split()[-1]) for k in _finn(_tre(side), "a", "visknapp")}
        radene = re.findall(r'id="rad-([A-Z0-9.]+)"', side)
        merket = side.count('class="stjerneknapp merket"')
        assert knappene["Alle"] == len(radene) and knappene["Min"] == merket and merket >= 3

    def test_min_liste_uten_merkede_har_knappene_over_avsnittet(self, ekte):  # noqa: F811
        """AK5. Ville feilet hvis Min liste uten merkede aksjer mistet «Alle /
        Min liste» da knappene ble flyttet ned til tabellen, eller hvis de sto
        etter avsnittet «Ingen aksjer i Min liste ennå»."""
        side = _side(ekte, "/min-liste")
        tre = _tre(side)
        assert 'class="tabellboks"' not in side
        nav = _finn(tre, "nav", "visvalg")
        assert len(nav) == 1 and _inni(nav[0], ANKERET)
        tomt = _finn(tre, "p", "tom-liste")
        assert len(tomt) == 1 and tomt[0]["tekst"].startswith("Ingen aksjer i Min liste ennå.")
        assert _plass(tre, nav[0]) < _plass(tre, tomt[0])
        knappene = _visknappene(side)
        assert urlsplit(knappene["Alle"]).fragment == ANKERET

    @pytest.mark.parametrize("adresse", ("/min-liste", "/min-liste?vis=alle", "/min-liste?sorter=kurs&orden=stigende"))
    def test_delen_rundt_knappene_er_lukket_riktig_uten_merkede(self, ekte, adresse):  # noqa: F811
        """AK5 og AK6 (gjennomgangen, BL2 og TH2). Ville feilet hvis delen
        omvisningens steg «Aksjene dine» peker på, ikke ble lukket der den
        skal når Min liste er tom: etter avsnittet «Ingen aksjer i Min liste
        ennå» uten tabell, og etter tabellen med «Alle». Da ville «Din egen
        liste» og resten av siden stått inni den, og siden hatt en div som
        aldri lukkes. Prøvd 07.12 ved å ta bort hver av de to </div>."""
        side = _side(ekte, adresse)
        tre = _tre(side)
        steget = rundturer()["min_liste"][0]
        assert steget.anker == DELEN
        delen = _med_id(tre, DELEN)
        assert delen["tag"] == "div"
        assert _inni(_med_id(tre, ANKERET), DELEN)
        assert _inni(_finn(tre, "nav", "visvalg")[0], DELEN)
        har_tabell = 'class="tabellboks"' in side
        assert har_tabell == ("vis=alle" in adresse)
        if har_tabell:
            assert _inni(_med_id(tre, "aksjene"), DELEN)
        else:
            assert _inni(_finn(tre, "p", "tom-liste")[0], DELEN)
        for utenfor in ("din-egen-liste", "egen-liste-tittel"):
            assert not _inni(_med_id(tre, utenfor), DELEN), (adresse, utenfor)
        for utenfor in _finn(tre, "footer") + _finn(tre, "section"):
            assert not _inni(utenfor, DELEN), (adresse, utenfor["tag"], utenfor["klasser"], utenfor["id"])
        uten_maler = re.sub(r"<template[ >].*?</template>", "", side, flags=re.DOTALL)
        assert len(re.findall(r"<div[ >]", uten_maler)) == uten_maler.count("</div>"), adresse

    @VERSJONENE
    def test_omvisningens_steg_aksjene_dine_har_knappene_og_tabellen(self, request, hvilken):
        """AK6. Ville feilet hvis steget «Aksjene dine» i Min liste pekte på
        bare tabellen, så ringen ikke tok med «Alle / Min liste», eller hvis
        delen det peker på, også tok med det som står under tabellen."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        steget = rundturer()["min_liste"][0]
        assert steget.tittel == "Aksjene dine"
        for adresse in ("/min-liste", "/min-liste?vis=alle", "/min-liste?sorter=kurs&orden=stigende"):
            tre = _tre(_side(klient, adresse))
            delen = _med_id(tre, steget.anker)
            for inni in (_finn(tre, "nav", "visvalg")[0], _med_id(tre, "aksjene"), _finn(tre, "h2", "aksjetittel")[0]):
                assert _inni(inni, steget.anker), (adresse, inni["tag"], inni["klasser"])
            for utenfor in ("perioden", "din-egen-liste"):
                assert not _inni(_med_id(tre, utenfor), steget.anker), (adresse, utenfor)
            assert delen["tag"] == "div"
        # Oversikten: steget «Tabellen» peker på tabellen som før (spørsmål 4).
        assert [s.anker for s in rundturer()["oversikt"] if s.tittel == "Tabellen"] == ["aksjene"]

    @VERSJONENE
    def test_hvert_anker_peker_paa_noe_som_finnes(self, request, hvilken):
        """AK7. Ville feilet hvis en lenke eller et skjema på en av sidene
        hadde et anker som ikke finnes som id på siden det går til, eller hvis
        en omdirigering etter stjernen, en bryter eller «Angre» sendte til et
        anker som ikke finnes."""
        klient = request.getfixturevalue(hvilken)
        symbolene = _merk_tre(klient)
        aksjen = f"/aksje/{AKSJEN[hvilken]}"
        hentet: dict[str, set[str]] = {}

        def idene(adresse: str) -> set[str]:
            if adresse not in hentet:
                hentet[adresse] = {e["id"] for e in _tre(_side(klient, adresse)) if e["id"]}
            return hentet[adresse]

        sidene = ["/", "/?vis=min", "/?sorter=kurs&orden=stigende", "/min-liste", "/min-liste?vis=alle"]
        sidene += ["/min-liste?sorter=kurs&orden=stigende", "/boersometer", aksjen, "/innstillinger", "/folg"]
        sett = 0
        for adresse in sidene:
            for el in _tre(_side(klient, adresse)):
                for navn in ("href", "action"):
                    maal = el["attr"].get(navn) or ""
                    if "#" not in maal or maal.startswith(("http://", "https://")):
                        continue
                    deler = urlsplit(maal)
                    if not deler.fragment:
                        continue
                    til = (deler.path or urlsplit(adresse).path) + (f"?{deler.query}" if deler.query else "")
                    if not deler.path and not deler.query:
                        til = adresse
                    assert deler.fragment in idene(til), (adresse, maal)
                    sett += 1
        assert sett > 40, sett

        def etter(svar) -> None:
            assert svar.status_code == 303
            deler = urlsplit(svar.headers["Location"])
            assert deler.fragment, svar.headers["Location"]
            til = deler.path + (f"?{deler.query}" if deler.query else "")
            assert deler.fragment in {e["id"] for e in _tre(_side(klient, til)) if e["id"]}, svar.headers["Location"]

        merk = "/min-liste/merk"
        etter(klient.post(merk, data={"symbol": symbolene[2], "til": "fjern", "tilbake": "/"}))
        etter(klient.post(merk, data={"symbol": symbolene[2], "til": "merk", "tilbake": "/min-liste?vis=alle"}))
        etter(klient.post(merk, data={"symbol": symbolene[2], "til": "fjern", "tilbake": "/min-liste"}))
        etter(klient.post(merk, data={"symbol": symbolene[1], "til": "fjern", "tilbake": "/?vis=min"}))
        for navn in app_modul.INNSTILLINGSANKER:
            etter(klient.post("/innstillinger", data={"navn": navn, "til": "paa"}))
        for til in app_modul.VALG_TILBAKE.values():
            deler = urlsplit(til)
            assert deler.fragment in idene(deler.path), til


# Hopper til ankeret og måler stedene. velgere er {navn: CSS-velger}; hver
# gir [topp, bunn, venstre, høyre] i vinduet, eller null når den ikke finnes.
MAAL = r"""
location.hash = %(anker)s;
await vent(150);
const velgere = %(velgere)s;
const deler = {};
for (const [navn, v] of Object.entries(velgere)) {
  const el = document.querySelector(v);
  const b = el ? el.getBoundingClientRect() : null;
  deler[navn] = b ? [b.top, b.bottom, b.left, b.right] : null;
}
ferdig({hoeyde: innerHeight, vidde: document.documentElement.clientWidth, rullet: scrollY,
        mest: document.documentElement.scrollHeight - innerHeight, deler});
"""


def _hopp(klient, tmp_path, bredde: int, adresse: str, velgere: dict[str, str]) -> dict:
    """Siden adressen går til, etter hoppet til ankeret i adressen."""
    deler = urlsplit(html_modul.unescape(adresse))
    assert deler.fragment, adresse
    side = _side(klient, deler.path + (f"?{deler.query}" if deler.query else ""))
    skript = MAAL % {"anker": json.dumps("#" + deler.fragment), "velgere": json.dumps(velgere)}
    return _kjoer(side, tmp_path, bredde, skript)


def _helt_i_vinduet(r: dict, navn: str) -> bool:
    b = r["deler"][navn]
    return b is not None and b[0] >= -0.5 and b[1] <= r["hoeyde"] + 0.5 and b[2] >= -0.5 and b[3] <= r["vidde"] + 0.5


def _loddrett_i_vinduet(r: dict, navn: str) -> bool:
    b = r["deler"][navn]
    return b is not None and b[0] >= -0.5 and b[1] <= r["hoeyde"] + 0.5


VED_TABELLEN = {
    "ankeret": "#" + ANKERET,
    "tittel": "h2.aksjetittel",
    "alle": "nav.visvalg a.visknapp:nth-of-type(1)",
    "min": "nav.visvalg a.visknapp:nth-of-type(2)",
    "tabellen": ".tabellboks",
    "sortert": "p.sortert",
    "kolonnen": "th[aria-sort] a.sorter",
}


@I_NETTLESER
class TestINettleseren:
    """AK2, AK3, AK6 og AK8: det som står i vinduet etter hoppet."""

    def _ved_tabellen(self, r: dict, adresse: str) -> None:
        for navn in ("tittel", "alle", "min"):
            assert _helt_i_vinduet(r, navn), (adresse, navn, r)
        tittel, alle, tabellen = r["deler"]["tittel"], r["deler"]["alle"], r["deler"]["tabellen"]
        # Delen med overskriften og knappene øverst, med lufta over ankeret,
        # når siden er lang nok til å rulle så langt. Overskriften står midt
        # for knappene når de står på samme linje, så den måles for seg.
        assert r["rullet"] > 0, (adresse, r)
        if r["rullet"] < r["mest"] - 1:
            assert r["deler"]["ankeret"][0] == pytest.approx(LUFT, abs=1), (adresse, r)
            assert tittel[0] <= KNAPPENE_SENEST and alle[0] <= KNAPPENE_SENEST, (adresse, r)
            # Overskriften og knappene på samme linje, i begge breddene.
            assert tittel[0] < alle[1] and alle[0] < tittel[1], (adresse, r)
            senest = TABELLEN_SENEST[r["deler"]["sortert"] is not None]
            assert max(tittel[1], alle[1]) - 0.5 <= tabellen[0] <= senest, (adresse, r)
        assert tabellen[0] < r["hoeyde"] - 100, (adresse, r)

    @BREDDENE
    @VERSJONENE
    @pytest.mark.parametrize("siden", ("/", "/?vis=min", "/min-liste", "/min-liste?vis=alle"))
    def test_knappene_synes_etter_alle_og_min_liste(self, request, tmp_path, hvilken, bredde, siden):
        """AK2. Ville feilet hvis overskriften «Aksjene», «Alle» eller «Min
        liste» sto over eller under kanten av vinduet etter et trykk på «Alle»
        eller «Min liste», på oversikten eller i Min liste, ved 1280 eller
        390 px, i demoen eller med basen til den ekte versjonen, eller hvis
        tabellen ikke sto rett under dem."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        knappene = _visknappene(_side(klient, siden))
        # Knappen som ikke er valgt, er den man trykker på for å bytte.
        til = knappene["Min"] if siden in ("/", "/min-liste?vis=alle") else knappene["Alle"]
        self._ved_tabellen(_hopp(klient, tmp_path, bredde, til, VED_TABELLEN), til)

    @BREDDENE
    @VERSJONENE
    @pytest.mark.parametrize("siden", ("/", "/min-liste"))
    def test_kolonnenavnet_og_linja_synes_etter_sorteringen(self, request, tmp_path, hvilken, bredde, siden):
        """AK3. Ville feilet hvis kolonnenavnet man sorterte på, sto over
        eller under kanten av vinduet etter hoppet, eller hvis linja «Sortert
        på …» med «Standard rekkefølge», overskriften eller knappene gjorde
        det. Sidelengs på smal skjerm er spørsmål 1 i spesifikasjonen."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        sorter = _finn(_tre(_side(klient, siden)), "a", "sorter")
        for lenke in (sorter[0], sorter[4]):
            til = lenke["attr"]["href"]
            r = _hopp(klient, tmp_path, bredde, til, VED_TABELLEN)
            self._ved_tabellen(r, til)
            assert _helt_i_vinduet(r, "sortert"), (til, r)
            assert _loddrett_i_vinduet(r, "kolonnen"), (til, r)
            assert r["deler"]["kolonnen"][1] <= KOLONNEN_SENEST, (til, r)

    @BREDDENE
    @VERSJONENE
    def test_ringen_i_omvisningen_tar_med_knappene(self, request, tmp_path, hvilken, bredde):
        """AK6. Ville feilet hvis ringen i steget «Aksjene dine» bare gikk
        rundt tabellen, eller hvis «Alle» og «Min liste» sto utenfor vinduet
        når steget vises, ved 1280 eller 390 px."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        r = _kjoer(
            _side(klient, "/min-liste?vis=alle"),
            tmp_path,
            bredde,
            r"""
            document.querySelector("button.vis-meg-rundt").click();
            await vent(200);
            const ring = document.querySelector(".omvisning-merket");
            const nav = document.querySelector("nav.visvalg");
            const b = nav.getBoundingClientRect(), g = ring ? ring.getBoundingClientRect() : null;
            ferdig({tittel: (document.getElementById("omvisning-tittel") || {}).textContent || null,
                    ringer: document.querySelectorAll(".omvisning-merket").length,
                    knappene: !!ring && ring.contains(nav),
                    tabellen: !!ring && ring.contains(document.querySelector(".tabellboks")),
                    overskriften: !!ring && ring.contains(document.querySelector("h2.aksjetittel")),
                    perioden: !!ring && ring.contains(document.getElementById("perioden")),
                    nav: [b.top, b.bottom, b.left, b.right], ring: g ? [g.top, g.bottom] : null,
                    hoeyde: innerHeight, vidde: document.documentElement.clientWidth});
            """,
        )
        assert r["tittel"] == "Aksjene dine" and r["ringer"] == 1, r
        assert r["knappene"] and r["tabellen"] and r["overskriften"] and not r["perioden"], r
        topp, bunn, venstre, hoeyre = r["nav"]
        assert topp >= 0 and bunn <= r["hoeyde"] and venstre >= 0 and hoeyre <= r["vidde"], r
        # Ringen står øverst når delen er høyere enn vinduet.
        assert r["ring"][0] >= 0, r

    @BREDDENE
    @VERSJONENE
    def test_de_andre_knappene_synes_etter_hoppet(self, request, tmp_path, hvilken, bredde):
        """AK8. Ville feilet hvis en periodeknapp, en pil for forrige eller
        neste børsdag eller «Vis dagen» på oversikten, i Min liste eller på
        børsometeret, en periodeknapp på aksjesiden, bryteren «Vis KI-tekst»
        på aksjesiden eller ved «Børsdagen kort fortalt», pilene for måned,
        «Alle» eller «Vis» i filteret i «Følg en aksje», en bryter i
        Innstillinger eller stjernen sto utenfor vinduet etter hoppet sitt,
        ved 1280 eller 390 px, i demoen eller med basen til den ekte
        versjonen (gjennomgangen, TH1). Det en versjon ikke har på siden, som
        KI-teksten uten modell, måles ikke der, og lista nederst sier hva som
        minst skal være målt i hver versjon."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        aksjen = f"/aksje/{AKSJEN[hvilken]}"
        maalt: set[str] = set()

        def maal(navn: str, adresse: str, velger: str, maa_rulle: bool = True) -> None:
            adresse = html_modul.unescape(adresse)
            r = _hopp(klient, tmp_path, bredde, adresse, {"knappen": velger})
            assert _helt_i_vinduet(r, "knappen"), (navn, adresse, r)
            assert r["rullet"] > 0 or not maa_rulle, (navn, adresse, r)
            maalt.add(navn)

        # H7 og H8: periodeknappene, pilene og «Vis dagen».
        for siden in ("/", "/min-liste", "/boersometer", aksjen):
            tre = _tre(_side(klient, siden))
            lenkene = [e for e in tre if e["tag"] == "a" and any("periodevalg" in o["klasser"] for o in e["over"])]
            perioder = [e["attr"]["href"] for e in lenkene if "periode=1-uke" in e["attr"]["href"]]
            assert perioder, siden
            maal(f"periode {siden}", perioder[0], "nav.periodevalg a[aria-current]")
            for pil in [e["attr"]["href"] for e in lenkene if "pil" in e["klasser"]][:1]:
                maal(f"pil {siden}", pil, "nav.periodevalg a.pil, nav.periodevalg span.pil")
            skjema = [e for e in tre if e["tag"] == "form" and any("periodevalg" in o["klasser"] for o in e["over"])]
            dagen = [e for e in tre if e["tag"] == "input" and e["id"] == "velg-dag" and e["attr"].get("value")]
            if skjema and dagen and siden != aksjen:
                deler = urlsplit(skjema[0]["attr"]["action"])
                skjulte = [e["attr"] for e in tre if e["tag"] == "input" and any(o is skjema[0] for o in e["over"])]
                ledd = "&".join(f"{a['name']}={a['value']}" for a in skjulte if a.get("type") == "hidden")
                til = f"{deler.path}?{ledd}&dag={dagen[0]['attr']['value']}#{deler.fragment}"
                maal(f"vis dagen {siden}", til, "nav.periodevalg button[type=submit]")
        # H11: pilene for måned.
        tre = _tre(_side(klient, aksjen))
        for pil in [e["attr"]["href"] for e in _finn(tre, "a", "pil") if "maaned=" in e["attr"]["href"]][:1]:
            maal("måned", pil, "nav.maanedspiler")
        # H9 og H10: bryterne «Vis KI-tekst», når siden har dem.
        for navn, tilbake, velger in (("ki aksjen", aksjen, "form.ki-bryter"), ("ki dagen", "/", "form.dagsbryter")):
            if f'class="{velger.split(".")[1]}"' in _side(klient, tilbake):
                svar = klient.post("/ki", data={"til": "av", "tilbake": tilbake})
                assert svar.status_code == 303
                maal(navn, svar.headers["Location"], f"{velger} button")
        # H13: filteret i «Følg en aksje».
        tre = _tre(_side(klient, "/folg"))
        alle = [e["attr"]["href"] for e in _finn(tre, "a", "valgbrikke")]
        assert alle and alle[0].endswith("#filteret")
        maal("filteret alle", alle[0], "#filteret a.valgbrikke", maa_rulle=False)
        maal("filteret vis", "/folg?q=&sorter=omsatt#filteret", "#filteret input[type=search]", maa_rulle=False)
        # H12: bryterne i Innstillinger.
        for navn, anker in app_modul.INNSTILLINGSANKER.items():
            svar = klient.post("/innstillinger", data={"navn": navn, "til": "paa"})
            maal(f"innstillinger {navn}", svar.headers["Location"], f"#{anker} form button", maa_rulle=False)
        # H4: stjernen på en rad som står. Rad nummer åtte (indeks 7) står et
        # stykke ned i tabellen, så siden må rulle for å vise den, og er ikke
        # blant de tre _merk_tre alt har merket.
        symbol = re.findall(r'<form id="rad-([A-Z0-9.]+)"', _side(klient, "/"))[7]
        svar = klient.post("/min-liste/merk", data={"symbol": symbol, "til": "merk", "tilbake": "/"})
        maal("stjernen", svar.headers["Location"], f"#rad-{symbol} button")

        faste = {"periode /", "periode /min-liste", "periode /boersometer", f"periode {aksjen}", "pil /", "vis dagen /"}
        faste |= {"filteret alle", "filteret vis", "stjernen"} | {
            f"innstillinger {n}" for n in app_modul.INNSTILLINGSANKER
        }
        if hvilken == "demoen":
            faste |= {"måned", "ki aksjen", "ki dagen", "pil /boersometer", "vis dagen /min-liste"}
        assert faste <= maalt, sorted(faste - maalt)

    @BREDDENE
    @VERSJONENE
    def test_lagre_notatet_synes_etter_hoppet(self, request, tmp_path, hvilken, bredde):
        """H14 (gjennomgangen, AK2). Ville feilet hvis «Lagre notatet» på
        aksjesiden eller det nye notatet sto utenfor vinduet etter at notatet
        er lagret og siden har hoppet til «Mine notater», eller hvis
        overskriften «Mine notater» og det nyeste notatet ikke sto i vinduet
        når knappen «Mine notater» øverst går til Min liste uten skript, ved
        1280 eller 390 px, i demoen eller med basen til den ekte versjonen.
        Knappene på et notat lenger ned i lista er spørsmål 6 i
        spesifikasjonen. Rettet 2026-12-08 (story 8.37b): etter lagringen har aksjen
        et kort, og skjemaet for et nytt notat står ikke. Da måles
        kvitteringen, kortet og knappen «Legg til» i det. Landingen etter
        «Legg til» og «Slett» står i tests/test_notatkortet_8_37b.py."""
        klient = request.getfixturevalue(hvilken)
        symbolene = _merk_tre(klient)
        aksjen = f"/aksje/{AKSJEN[hvilken]}"
        tre = _tre(_side(klient, aksjen))
        # Rettet 2026-12-08 (story 8.37b): demoaksjen har alt et kort, og da står ikke skjemaet for et
        # nytt notat. Kortet slettes først.
        for slett in [e for e in _finn(tre, "form", "slett-notat") if _inni(e, "mine-notater")]:
            felt = {e["attr"]["name"]: e["attr"]["value"] for e in tre if e["tag"] == "input" and slett in e["over"]}
            assert klient.post(slett["attr"]["action"], data={**felt, "bekreftet": "1"}).status_code == 303
        tre = _tre(_side(klient, aksjen))
        skjema = [e for e in _finn(tre, "form", "nytt-notat") if _inni(e, "mine-notater")]
        assert len(skjema) == 1 and skjema[0]["attr"]["action"] == f"{aksjen}/notat"
        data = {e["attr"]["name"]: e["attr"]["value"] for e in tre if e["tag"] == "input" and skjema[0] in e["over"]}
        svar = klient.post(f"{aksjen}/notat", data={**data, "tekst": "Notat fra testen av hoppene"})
        assert svar.status_code == 303 and svar.headers["Location"].endswith(
            f"lagret={AKSJEN[hvilken]}#mine-notater"
        ), svar.headers
        velgere = {
            "delen": "main section.notater",
            "kvitteringen": "main section.notater .notatkvittering",
            "knappen": "main section.notater form.legg-til button",
            "notatet": "main section.notater .notatliste > li",
        }
        r = _hopp(klient, tmp_path, bredde, svar.headers["Location"], velgere)
        assert r["rullet"] > 0 and _helt_i_vinduet(r, "kvitteringen") and _helt_i_vinduet(r, "knappen"), r
        # Delen øverst i vinduet, når siden er lang nok under den til å rulle
        # så langt. Ellers står siden nederst, med delen lenger ned i vinduet.
        if r["rullet"] < r["mest"] - 1:
            assert r["deler"]["delen"][0] == pytest.approx(0, abs=1), r
        assert 0 <= r["deler"]["notatet"][0] < r["hoeyde"] - 100, r
        # A1: «Mine notater» øverst, uten skript, og notatet i Min liste.
        assert symbolene
        knappen = [e["attr"]["href"] for e in _finn(tre, "a", "notatknapp")]
        assert knappen == ["/min-liste#mine-notater"]
        velgere = {"tittel": "#notater-tittel", "notatet": "main section.notater .notatliste > li"}
        r = _hopp(klient, tmp_path, bredde, knappen[0], velgere)
        assert r["rullet"] > 0 and _helt_i_vinduet(r, "tittel"), r
        assert 0 <= r["deler"]["notatet"][0] < r["hoeyde"] - 100, r

    @VERSJONENE
    def test_lagre_notatet_i_panelet_synes_etter_hoppet(self, request, tmp_path, hvilken):
        """H15 (gjennomgangen, AK2). Ville feilet hvis panelet «Mine notater»
        ikke sto åpent etter at et notat er lagret fra det og appen har sendt
        tilbake til #notatpanel, eller hvis «Lagre notatet» eller det nye
        notatet i panelet sto utenfor vinduet, ved 1280 px. Under 1056 px har
        siden ikke panelet: knappen går til Min liste (testen over)."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        mal = _side(klient, "/").split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
        symbol = re.search(r'<option value="([A-Z0-9.]+)"', mal).group(1)
        assert 'action="/notat"' in mal and 'name="tilbake" value="/"' in mal
        svar = klient.post("/notat", data={"symbol": symbol, "tekst": "Notat fra panelet i testen", "tilbake": "/"})
        # Rettet 2026-12-08 (story 8.37b): med kvitteringen (lagret=<symbol>,panel) for et nytt kort, og til
        # kortet når aksjen alt har et, som den første i valget har i demoen.
        ventet = (f"/?lagret={symbol},panel#notatpanel", f"/#notatpanel-kort-{symbol}")
        assert svar.status_code == 303 and svar.headers["Location"].endswith(ventet), svar.headers
        maal = r"""
        await vent(300);
        const boks = (v) => { const el = document.querySelector(v); if (!el) return null;
                              const b = el.getBoundingClientRect(); return [b.top, b.bottom, b.left, b.right]; };
        ferdig({anker: location.hash, aapent: document.documentElement.classList.contains("notatpanel-aapent"),
                skjult: document.getElementById("notatpanel").hidden,
                panelet: boks("#notatpanel"), knappen: boks("#notatpanel form.nytt-notat button"),
                notatet: boks("#notatpanel .notatliste > li"),
                teksten: (document.querySelector("#notatpanel .notatliste > li") || {}).textContent || "",
                hoeyde: innerHeight, vidde: document.documentElement.clientWidth});
        """
        # Siden lastes med ankeret, som etter omdirigeringen: den første siden
        # går bare videre til den andre, som måler.
        r = _kjoer(
            _side(klient, "/"),
            tmp_path,
            1280,
            'location.href = "neste.html#notatpanel";',
            neste=(_side(klient, "/"), maal),
        )
        # Skriptet tar ankeret bort fra adressen når panelet er åpnet.
        assert r["aapent"] and not r["skjult"], r
        assert "Notat fra panelet i testen" in r["teksten"], r
        for navn in ("panelet", "knappen"):
            topp, bunn, venstre, hoeyre = r[navn]
            assert topp >= 0 and bunn <= r["hoeyde"] and venstre >= 0 and hoeyre <= r["vidde"], (navn, r)
        assert 0 <= r["notatet"][0] < r["hoeyde"] - 50, r
