"""Story 8.48: omvisningen i to deler prøvd i nettleseren.

Som test_omvisningen_8_37c_nettleser.py: siden lages av Flasks testklient mot
demobasen i tmp_path og åpnes fra fila i Edge eller Chrome uten hode, uten
server og uten noe fra nettet (AD-8). Omvisningen går mellom sider, så hver
del av den åpnes for seg med omvisningen på det første steget der, og
testskriptet trykker på knappen på Nestes plass. Hvor omvisningen går, fanges
i window.omvisningGaa (hjelp.js). Finnes ingen nettleser, hoppes testene over
lokalt; i CI feiler de.
"""

import json
import os

import pytest

import omvisning
from test_hjelpefeltet import NETTLESER
from test_omvisningen_8_37c import dataene, demomal, klient  # noqa: F401
from test_omvisningen_8_37c_nettleser import _kjoer

pytestmark = pytest.mark.skipif(
    NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome å prøve omvisningen i"
)

STOERRELSENE = [(1366, 768), (1920, 1080)]
BREDDE, HOEYDE = 1366, 768
DEL_1 = [1, 2, 6, 13, 14, 15, 16, 17, 18, 5, 12, 24, 3]
DEL_2 = [4, 7, 8, 10, 11, 9, 23, 25, 26, 19, 20, 21, 27, 22, 28, 29, 30]
VALGSTEGET = 0
FRA_KODET = "fra=%2Fmin-liste%3Fvis%3Dalle"
# Stegene der boksen står øverst i vinduet. Funnet i testen av main 14.12
# (svaret kl. 18:35, AK38 fra 8.44): fra 640 px står boksen nede til høyre
# også i steg 15 og 16, så knappene står på samme sted i alle steg.
OEVERST: set[int] = set()

# Delene av omvisningen i demoen, side for side, i rekkefølgen den går.
SEGMENTENE = [
    ("oversikt", [1, 2, 6]),
    ("aksje", [13, 14, 15, 16, 17, 18]),
    ("oversikt", [5, 12]),
    ("boersometer", [24]),
    ("oversikt", [3, VALGSTEGET, 4, 7]),
    ("sortert", [8]),
    ("oversikt", [10, 11, 9]),
    ("boersometer", [23, 25]),
    ("min_liste", [26]),
    ("aksje fra Min liste", [19]),
    ("investorside", [20]),
    ("aksje fra Min liste", [21, 27, 22]),
    ("folg", [28, 29]),
    ("innstillinger", [30]),
]


def _adressen(side: str, aksjen: str) -> str:
    return {
        "oversikt": "/",
        "sortert": omvisning.ADRESSE_SORTERT,
        "aksje": aksjen,
        "aksje fra Min liste": f"{aksjen}?{FRA_KODET}",
        "investorside": f"/investorside/{aksjen.removeprefix('/aksje/')}",
        "boersometer": "/boersometer",
        "min_liste": "/min-liste?vis=alle",
        "folg": "/folg",
        "innstillinger": "/innstillinger",
    }[side]


def _foer(
    adresse: str,
    *,
    i: int | None = None,
    aksjen: str = "",
    vist: str | None = "ja",
    i_fanen: bool = False,
    delen: str | None = None,
    bare_foerste_lasting: bool = False,
    gammel: str | None = None,
) -> str:
    """Før skriptet: adressen siden har i appen, omvisningen på indeksen i
    eller ikke i gang, gangene den har åpnet seg selv, om den alt har vært i
    gang i fanen, og at testen fanger hvor den går. Med bare_foerste_lasting
    settes lagringen bare første gang siden lastes i fanen, så en ny lasting
    ser det omvisningen skrev (gjennomgangen av 8.48, M3). Gruppens svar
    14.12 kl. 10:50 (spørsmål 10): nøklene er 8.44s for demoen, og gammel er
    verdien i den gamle nøkkelen ose-omvisning-vist, som ikke leses."""
    tilstand = (
        f"sessionStorage.setItem('ose-omvisning', JSON.stringify({{i: {i}, retning: 1, adresse: {json.dumps(adresse)}}}));"
        if i is not None
        else "sessionStorage.removeItem('ose-omvisning');"
    )
    vist_ = f"localStorage.setItem('ose-omvisning-demo', {json.dumps(vist)});" if vist else ""
    if gammel:
        vist_ += f"localStorage.setItem('ose-omvisning-vist', {json.dumps(gammel)});"
    fanen = "sessionStorage.setItem('ose-omvisning-i-fanen-demo', '1');" if i_fanen else ""
    if delen:
        fanen += f"sessionStorage.setItem('ose-omvisning-delen', {json.dumps(delen)});"
    foerst, slutt = "", ""
    if bare_foerste_lasting:
        foerst = "if (!sessionStorage.getItem('proeve-lastet')) { sessionStorage.setItem('proeve-lastet', '1');"
        slutt = "}"
    return (
        "<script>"
        f"window.omvisningAdressen = {json.dumps(adresse)};"
        "window.gikk = []; window.omvisningGaa = (a) => window.gikk.push(a);"
        f"try {{ {foerst}localStorage.removeItem('ose-omvisning-demo'); localStorage.removeItem('ose-omvisning-vist');"
        "sessionStorage.removeItem('ose-omvisning-i-fanen-demo'); sessionStorage.removeItem('ose-omvisning-delen');"
        f"{vist_}{tilstand}{fanen}"
        "sessionStorage.setItem('ose-omvisning-hopp', '[]');"
        "sessionStorage.removeItem('ose-omvisning-mangler');"
        f"sessionStorage.setItem('ose-omvisning-aksje', {json.dumps(aksjen)});"
        "sessionStorage.removeItem('hjelpefelt-side');"
        f"{slutt} }} catch (e) {{}}"
        "</script>"
    )


def _teller(nr: int) -> str:
    if nr == VALGSTEGET:
        return ""
    if nr in DEL_1:
        return f"Del 1: {DEL_1.index(nr) + 1} av {len(DEL_1)}"
    return f"Del 2: {DEL_2.index(nr) + 1} av {len(DEL_2)}"


# Testskriptet: for hvert steg måles de tre knappene, og så trykkes knappen på
# Nestes plass, til siste steg i delen.
GJENNOM = """
  const ut = {steg: []};
  const r = (el) => { const x = el.getBoundingClientRect(); return [x.top, x.bottom, x.left, x.right].map(Math.round); };
  await vent(80);
  for (let n = 0; n < ANTALL; n++) {
    const boks = document.querySelector(".omvisning");
    if (!boks) { ut.feil = "ingen boks ved steg " + n; break; }
    const k = (v) => boks.querySelector(".omvisning-knapper " + v);
    const avslutt = k(".omvisning-lukk"), tilbake = k(".omvisning-tilbake"), neste = k(".omvisning-neste");
    ut.steg.push({
      tittel: boks.querySelector("h2").textContent,
      teller: boks.querySelector(".omvisning-teller").textContent,
      avslutt: [r(avslutt), avslutt.textContent, avslutt.hidden],
      tilbake: [r(tilbake), tilbake.textContent, tilbake.hidden],
      neste: [r(neste), neste.textContent, neste.disabled, neste.hidden],
    });
    if (n < ANTALL - 1) { neste.click(); await vent(80); }
  }
  ferdig(ut);
"""


def _overlapper(a, b) -> bool:
    return a[2] < b[3] and a[3] > b[2] and a[0] < b[1] and a[1] > b[0]


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE)
def test_knappene_paa_samme_sted_i_begge_delene(klient, tmp_path, bredde, hoeyde):  # noqa: F811
    """AK3, AK4 og AK5: ville feilet hvis «Tilbake» eller knappen på Nestes
    plass flyttet seg i ett steg, også i valgsteget («Fortsett til del 2») og
    det siste steget, hvis avslutt sto oppå en av dem, hvis knappene hadde
    andre navn enn i instruksjonen, eller telleren talte feil i en del."""
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    alle = []
    for n, (side, numrene) in enumerate(SEGMENTENE):
        adresse = _adressen(side, aksjen)
        html = klient.get(adresse).data.decode("utf-8")
        steg = dataene(html)["steg"]
        i = next(j for j, s in enumerate(steg) if s["nr"] == numrene[0])
        mappe = tmp_path / f"del-{n}"
        mappe.mkdir()
        r = _kjoer(
            html,
            mappe,
            bredde,
            hoeyde,
            GJENNOM.replace("ANTALL", str(len(numrene))),
            _foer(adresse, i=i, aksjen=aksjen),
        )
        assert "feil" not in r, (side, numrene, r)
        titlene = {s["nr"]: s["tittel"] for s in steg}
        assert [s["tittel"] for s in r["steg"]] == [titlene[nr] for nr in numrene], (side, r)
        alle += list(zip(numrene, r["steg"], strict=True))
    assert [nr for nr, _ in alle] == [*DEL_1, VALGSTEGET, *DEL_2]
    for nr, s in alle:
        assert s["teller"] == _teller(nr), (nr, s["teller"])
        navnene = (s["avslutt"][1], s["tilbake"][1], s["neste"][1])
        if nr == VALGSTEGET:
            assert navnene == ("Utforsk selv", "Tilbake", "Fortsett til del 2"), (nr, s)
        elif nr == DEL_2[-1]:
            assert navnene == ("Ferdig", "Tilbake", "Neste") and s["neste"][2] is True, (nr, s)
        else:
            assert navnene == ("Lukk", "Tilbake", "Neste") and s["neste"][2] is False, (nr, s)
        assert not (s["avslutt"][2] or s["tilbake"][2] or s["neste"][3]), (nr, "en knapp er skjult", s)
        assert not _overlapper(s["avslutt"][0], s["tilbake"][0]), (nr, s)
        assert not _overlapper(s["avslutt"][0], s["neste"][0]), (nr, s)
    nede = [s for nr, s in alle if nr not in OEVERST]
    assert len({tuple(s["tilbake"][0]) for s in nede}) == 1, {tuple(s["tilbake"][0]) for s in nede}
    assert len({tuple(s["neste"][0]) for s in nede}) == 1, {tuple(s["neste"][0]) for s in nede}
    # Avslutt har sin egen plass: høyre kant og høyden er de samme, selv om
    # navnet er «Lukk», «Utforsk selv» eller «Ferdig». Gruppens svar 14.12
    # kl. 10:50 (spørsmål 11): til høyre, rett foran «Tilbake», som AK43 c i
    # 8.44 (svaret 12.12 kl. 16:30). Ville feilet med knappen til venstre.
    assert len({(s["avslutt"][0][0], s["avslutt"][0][3]) for s in nede}) == 1, [s["avslutt"] for s in nede]
    for s in nede:
        assert 0 < s["tilbake"][0][2] - s["avslutt"][0][3] <= 12, ("avslutt står ikke rett foran «Tilbake»", s)


# Gjennomgangen av 8.48 (M2, valg b): ikke et lag over siden, men lyttere i
# fangstfasen som stopper trykk utenfor boksen og hjelpen, så siden kan
# rulles og musa kan føres over grafen. Nettleseren uten hode kan ikke lage
# ekte trykk, så testskriptet setter window.omvisningSomBrukeren, og
# hjelp.js behandler hendelsene herfra som om brukeren gjorde dem. proev()
# sier om lytteren på siden ble nådd, og om hendelsen ble hindret.
STOPPES = """
  window.omvisningSomBrukeren = true;
  const proev = (el, hendelse) => {
    let naadde = false;
    const lytt = (e) => { naadde = true; e.preventDefault(); };
    el.addEventListener(hendelse.type, lytt);
    el.dispatchEvent(hendelse);
    el.removeEventListener(hendelse.type, lytt);
    return [naadde, hendelse.defaultPrevented];
  };
  const mus = (type) => new MouseEvent(type, {bubbles: true, cancelable: true, button: type === "auxclick" ? 1 : 0});
"""


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE)
def test_trykk_paa_siden_stoppes(klient, tmp_path, bredde, hoeyde):  # noqa: F811
    """AK7 etter M2 (b): ville feilet hvis et trykk, et trykk med midtre
    knapp, pointerdown eller mousedown på en lenke, et skjema som sendes,
    eller Enter i et felt på siden nådde siden mens omvisningen var åpen,
    hvis noe lå over siden (laget), hvis knappene i boksen ikke kunne
    trykkes, hvis fokus kunne flyttes ut på siden, eller hvis trykkene
    fortsatt ble stoppet etter «Lukk»."""
    html = klient.get("/").data.decode("utf-8")
    skriptet = (
        "await vent(80);"
        + STOPPES
        + """
      const lenke = document.querySelector("header.stripe a.sideknapp");
      const ut = {
        klikk: proev(lenke, mus("click")),
        midtre: proev(lenke, mus("auxclick")),
        peker: proev(lenke, new PointerEvent("pointerdown", {bubbles: true, cancelable: true}))[0],
        ned: proev(lenke, mus("mousedown")),
        sendt: proev(document.querySelector("form.stjerne"), new Event("submit", {bubbles: true, cancelable: true})),
        enter: proev(document.getElementById("velg-dag"),
                     new KeyboardEvent("keydown", {key: "Enter", bubbles: true, cancelable: true})),
        lag: document.querySelectorAll(".omvisning-lag").length,
      };
      const x = lenke.getBoundingClientRect();
      const paaSiden = document.elementFromPoint(x.left + x.width / 2, x.top + x.height / 2);
      ut.siden = Boolean(paaSiden && lenke.contains(paaSiden));
      const n = document.querySelector(".omvisning .omvisning-neste").getBoundingClientRect();
      const iBoksen = document.elementFromPoint(n.left + n.width / 2, n.top + n.height / 2);
      ut.knappen = Boolean(iBoksen && iBoksen.closest(".omvisning-neste"));
      const tittel = document.querySelector(".omvisning h2").textContent;
      document.querySelector(".omvisning .omvisning-neste").dispatchEvent(mus("click"));
      await vent(80);
      ut.neste = document.querySelector(".omvisning h2").textContent !== tittel;
      lenke.focus();
      await vent(30);
      ut.fokus = Boolean(document.activeElement && document.activeElement.closest(".omvisning"));
      document.querySelector(".omvisning .omvisning-lukk").dispatchEvent(mus("click"));
      await vent(80);
      ut.boks = Boolean(document.querySelector(".omvisning"));
      ut.etter = proev(lenke, mus("click"));
      ferdig(ut);
    """
    )
    r = _kjoer(html, tmp_path, bredde, hoeyde, skriptet, _foer("/", i=0))
    assert r == {
        "klikk": [False, True],
        "midtre": [False, True],
        "peker": False,
        "ned": [False, True],
        "sendt": [False, True],
        "enter": [False, True],
        "lag": 0,
        "siden": True,
        "knappen": True,
        "neste": True,
        "fokus": True,
        "boks": False,
        "etter": [True, True],
    }, r


def test_trykk_i_notatpanelet_stoppes(klient, tmp_path):  # noqa: F811
    """L7: panelet «Mine notater» som omvisningen åpner i steg 27, kan ikke
    brukes mens omvisningen står. Ville feilet hvis «Lukk» i panelet nådde
    panelet og lukket det, eller «Flytt» i panelet flyttet det."""
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    adresse = f"{aksjen}?{FRA_KODET}"
    html = klient.get(adresse).data.decode("utf-8")
    i = next(j for j, s in enumerate(dataene(html)["steg"]) if s["nr"] == 27)
    skriptet = (
        "await vent(80);"
        + STOPPES
        + """
      const panel = document.getElementById("notatpanel");
      const foer = Boolean(panel && !panel.hidden);
      ferdig({foer, tittel: document.querySelector(".omvisning h2").textContent,
              lukk: proev(panel.querySelector("button.panellukk"), mus("click")),
              flytt: proev(panel.querySelector("button.panelflytt"), mus("click")),
              aapent: !panel.hidden});
    """
    )
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer(adresse, i=i, aksjen=aksjen))
    assert r == {
        "foer": True,
        "tittel": "Mine notater: alltid for hånden",
        "lukk": [False, True],
        "flytt": [False, True],
        "aapent": True,
    }, r


# Det som må nås med musa og fingeren mens omvisningen står: punktet midt i
# den delen av elementet som synes over boksen, og om elementFromPoint der
# gir elementet selv, ikke noe som ligger over det.
SYNES = """
  await vent(80);
  // Aksjesiden har to grafer, og bare den ene synes ved hver bredde.
  const el = Array.from(document.querySelectorAll(VELGER)).find((e) => e.getBoundingClientRect().width > 0);
  const b = document.querySelector(".omvisning").getBoundingClientRect();
  const r = el.getBoundingClientRect();
  const topp = Math.max(r.top, 0, BOKSEN_OEVERST ? b.bottom : 0) + 4;
  const bunn = Math.min(r.bottom, innerHeight, BOKSEN_OEVERST ? innerHeight : b.top) - 4;
  const treff = bunn > topp ? document.elementFromPoint(r.left + r.width / 2, (topp + bunn) / 2) : null;
  ferdig({tittel: document.querySelector(".omvisning h2").textContent, plass: bunn > topp,
          naas: Boolean(treff && treff.closest(VELGER)), ruller: el.scrollWidth > el.clientWidth});
"""


def test_tabellen_kan_rulles_sidelengs_ved_390_px(klient, tmp_path):  # noqa: F811
    """M2: ved 390 px ruller tabellen på oversikten sidelengs i boksen sin,
    og i steg 7 må brukeren kunne dra den, så den ringede kolonnen kommer
    fram og ringene følger med (G9). Ville feilet med et lag over siden, som
    tok imot fingeren og hjulet."""
    html = klient.get("/").data.decode("utf-8")
    i = next(j for j, s in enumerate(dataene(html)["steg"]) if s["nr"] == 7)
    skriptet = SYNES.replace("VELGER", json.dumps("#aksjene")).replace("BOKSEN_OEVERST", "false")
    r = _kjoer(html, tmp_path, 390, 844, skriptet, _foer("/", i=i))
    assert r == {"tittel": "Signalstyrke og retning", "plass": True, "naas": True, "ruller": True}, r


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE)
def test_musa_naar_grafen_i_steg_16(klient, tmp_path, bredde, hoeyde):  # noqa: F811
    """M1 og M2: steg 16 sier «Før musa over grafen for å se tallene hver
    dag.» Ville feilet med et lag over grafen, som tok imot musa."""
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    html = klient.get(aksjen).data.decode("utf-8")
    i = next(j for j, s in enumerate(dataene(html)["steg"]) if s["nr"] == 16)
    # Svaret 14.12 kl. 18:35: boksen står nede til høyre, og grafen synes over den.
    skriptet = SYNES.replace("VELGER", json.dumps("svg.graf")).replace("BOKSEN_OEVERST", "false")
    r = _kjoer(html, tmp_path, bredde, hoeyde, skriptet, _foer(aksjen, i=i, aksjen=aksjen))
    assert (r["tittel"], r["plass"], r["naas"]) == ("Merkene på kurslinja", True, True), r


@pytest.mark.parametrize(
    ("knappen", "ventet"),
    [
        (".omvisning-lukk", {"boks": False, "vist": "del1"}),
        (
            ".omvisning-neste",
            {"boks": True, "tittel": "Det viktigste først", "teller": "Del 2: 1 av 17", "vist": "del1"},
        ),
        (".omvisning-tilbake", {"boks": True, "teller": "Del 1: 13 av 13", "vist": "ja"}),
    ],
)
def test_valgsteget(klient, tmp_path, knappen, ventet):  # noqa: F811
    """AK4 og AK10: ville feilet hvis valgsteget ikke kom etter steg 3, hvis
    «Utforsk selv» ikke avsluttet, «Fortsett til del 2» ikke gikk til del 2,
    «Tilbake» ikke gikk til steg 3, eller del 1 ikke ble husket som gått
    gjennom etter «Utforsk selv» og «Fortsett til del 2»."""
    html = klient.get("/").data.decode("utf-8")
    i = next(j for j, s in enumerate(dataene(html)["steg"]) if s["nr"] == 3)
    skriptet = f"""
      await vent(80);
      document.querySelector(".omvisning .omvisning-neste").click();
      await vent(80);
      const valg = document.querySelector(".omvisning");
      const foer = {{tittel: valg.querySelector("h2").textContent, teller: valg.querySelector(".omvisning-teller").textContent}};
      valg.querySelector(".omvisning-knapper {knappen}").click();
      await vent(80);
      const boks = document.querySelector(".omvisning");
      ferdig({{foer, boks: Boolean(boks), tittel: boks ? boks.querySelector("h2").textContent : null,
              teller: boks ? boks.querySelector(".omvisning-teller").textContent : null,
              vist: localStorage.getItem("ose-omvisning-demo")}});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", i=i))
    assert r["foer"] == {"tittel": "Omvisning del 1 er ferdig", "teller": ""}, r
    for noekkel, verdi in ventet.items():
        assert r[noekkel] == verdi, (noekkel, r)


VALGENE = [
    "Del 1: Hvilke aksjer skilte seg ut – og hvorfor?",
    "Del 2: Slik bruker du resten av appen",
    "Hele omvisningen",
]


@pytest.mark.parametrize(
    ("valget", "ventet"),
    [
        (0, ("Velkommen til OSE Signal", "Del 1: 1 av 13", "1")),
        (1, ("Det viktigste først", "Del 2: 1 av 17", "2")),
        (2, ("Velkommen til OSE Signal", "Del 1: 1 av 13", "hele")),
    ],
)
def test_valget_under_omvisning(klient, tmp_path, valget, ventet):  # noqa: F811
    """AK6: ville feilet hvis «Omvisning» øverst startet omvisningen uten å
    spørre, hvis valgene ikke var de tre ordrett, eller et valg startet en
    annen del. Gjennomgangen av 8.48 (M2): ville også feilet hvis et trykk
    på siden nådde siden mens valget sto."""
    html = klient.get("/").data.decode("utf-8")
    skriptet = f"""
      await vent(80);
      document.querySelector(".omvisning-start").click();
      await vent(80);
      STOPPES_HER
      const boks = document.querySelector(".omvisning");
      const valgene = Array.from(boks.querySelectorAll(".omvisning-valget button")).map((b) => b.textContent);
      const foer = {{tittel: boks.querySelector("h2").textContent, valgene,
                    lukk: boks.querySelector(".omvisning-knapper .omvisning-lukk").textContent,
                    stoppet: proev(document.querySelector("header.stripe a.sideknapp"), mus("click"))}};
      boks.querySelectorAll(".omvisning-valget button")[{valget}].click();
      await vent(80);
      const etter = document.querySelector(".omvisning");
      ferdig({{foer, tittel: etter.querySelector("h2").textContent,
              teller: etter.querySelector(".omvisning-teller").textContent,
              delen: sessionStorage.getItem("ose-omvisning-delen")}});
    """.replace("STOPPES_HER", STOPPES)
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/"))
    assert r["foer"] == {"tittel": "Omvisning", "valgene": VALGENE, "lukk": "Lukk", "stoppet": [False, True]}, r
    assert (r["tittel"], r["teller"], r["delen"]) == ventet, r


def test_valget_fra_en_annen_side_gaar_til_oversikten(klient, tmp_path):  # noqa: F811
    """AK6: del 2 fra Børsometer starter på oversikten."""
    html = klient.get("/boersometer").data.decode("utf-8")
    skriptet = """
      await vent(80);
      document.querySelector(".omvisning-start").click();
      await vent(80);
      document.querySelectorAll(".omvisning .omvisning-valget button")[1].click();
      await vent(80);
      ferdig({gikk: window.gikk, delen: sessionStorage.getItem("ose-omvisning-delen"),
              steget: JSON.parse(sessionStorage.getItem("ose-omvisning"))});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/boersometer"))
    assert r == {"gikk": ["/"], "delen": "2", "steget": {"i": 0, "retning": 1, "adresse": "/"}}, r


@pytest.mark.parametrize(
    ("vist", "i_fanen", "ventet", "gammel"),
    [
        (None, False, (True, "1"), None),
        ("1", False, (True, "2"), None),
        ("2", False, (True, "3"), None),
        ("3", False, (False, "3"), None),
        ("del1", False, (False, "del1"), None),
        ("ja", False, (False, "ja"), None),
        (None, True, (False, None), None),
        # Gruppens svar 14.12 kl. 10:50 (spørsmål 10): «ja» i den gamle nøkkelen
        # leses ikke, så en som har sett omvisningen før, får del 1 opptil tre ganger.
        (None, False, (True, "1"), "ja"),
    ],
)
def test_aapner_seg_selv_de_tre_foerste_gangene(klient, tmp_path, vist, i_fanen, ventet, gammel):  # noqa: F811
    """AK10: ville feilet hvis omvisningen åpnet seg selv en fjerde gang,
    etter at del 1 var gått gjennom, to ganger i samme fane, eller på noe
    annet enn del 1. Gruppens svar 14.12 kl. 10:50 (spørsmål 10): ville
    feilet hvis «ja» i den gamle nøkkelen ose-omvisning-vist stoppet den."""
    html = klient.get("/").data.decode("utf-8")
    skriptet = """
      await vent(80);
      const boks = document.querySelector(".omvisning");
      ferdig({boks: Boolean(boks), teller: boks ? boks.querySelector(".omvisning-teller").textContent : null,
              vist: localStorage.getItem("ose-omvisning-demo")});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", vist=vist, i_fanen=i_fanen, gammel=gammel))
    assert (r["boks"], r["vist"]) == ventet, r
    if r["boks"]:
        assert r["teller"] == "Del 1: 1 av 13", r


ESC = 'document.activeElement.dispatchEvent(new KeyboardEvent("keydown", {key: "Escape", bubbles: true}));'


@pytest.mark.parametrize("handling", ["Lukk", "Esc"])
@pytest.mark.parametrize(("vist", "etter"), [(None, "1"), ("2", "3")])
def test_lukk_i_del_1_stopper_bare_denne_gangen(klient, tmp_path, handling, vist, etter):  # noqa: F811
    """Gruppens svar 14.12 kl. 01:08 (steg 1): «Lukk» midt i del 1 stopper
    bare denne gangen. Omvisningen åpner seg igjen neste gang, høyst 3 ganger
    i alt, og slutter først etter «Utforsk selv» eller «Fortsett til del 2».
    Ville feilet hvis «Lukk» eller Esc i del 1 skrev at del 1 var gått
    gjennom, eller gangen ikke ble talt."""
    html = klient.get("/").data.decode("utf-8")
    gjoer = 'document.querySelector(".omvisning .omvisning-lukk").click();' if handling == "Lukk" else ESC
    skriptet = f"""
      await vent(80);
      const foer = Boolean(document.querySelector(".omvisning"));
      document.querySelector(".omvisning .omvisning-neste").click();
      await vent(80);
      {gjoer}
      await vent(80);
      ferdig({{foer, boks: Boolean(document.querySelector(".omvisning")),
              vist: localStorage.getItem("ose-omvisning-demo")}});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", vist=vist))
    assert r == {"foer": True, "boks": False, "vist": etter}, r


def test_esc_i_valgsteget_stopper_bare_denne_gangen(klient, tmp_path):  # noqa: F811
    """Spørsmål 12 (L12), gruppens svar 14.12 kl. 10:50 etter forslaget: Esc i
    valgsteget lukker som «Lukk», og del 1 regnes ikke som gått gjennom, mens
    «Utforsk selv» på samme plass skriver del1 (test_valgsteget). Ville
    feilet hvis Esc i valgsteget skrev del1, eller ikke lukket."""
    html = klient.get("/").data.decode("utf-8")
    i = next(j for j, s in enumerate(dataene(html)["steg"]) if s["nr"] == 3)
    skriptet = f"""
      await vent(80);
      document.querySelector(".omvisning .omvisning-neste").click();
      await vent(80);
      const tittel = document.querySelector(".omvisning h2").textContent;
      {ESC}
      await vent(80);
      ferdig({{tittel, boks: Boolean(document.querySelector(".omvisning")),
              vist: localStorage.getItem("ose-omvisning-demo")}});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", i=i, vist="1", i_fanen=True))
    assert r == {"tittel": "Omvisning del 1 er ferdig", "boks": False, "vist": "1"}, r


def test_hele_omvisningen_stopper_ikke_selvaapningen(klient, tmp_path):  # noqa: F811
    """Gruppens svar 14.12 kl. 01:08: selvåpningen slutter først etter
    «Utforsk selv» eller «Fortsett til del 2». «Hele omvisningen» har ikke
    valgsteget (spørsmål 4), så «Neste» fra steg 3 til del 2 skriver ikke at
    del 1 er gått gjennom."""
    html = klient.get("/").data.decode("utf-8")
    i = next(j for j, s in enumerate(dataene(html)["steg"]) if s["nr"] == 3)
    skriptet = """
      await vent(80);
      document.querySelector(".omvisning .omvisning-neste").click();
      await vent(80);
      const boks = document.querySelector(".omvisning");
      ferdig({tittel: boks.querySelector("h2").textContent, teller: boks.querySelector(".omvisning-teller").textContent,
              vist: localStorage.getItem("ose-omvisning-demo")});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", i=i, vist="1", i_fanen=True, delen="hele"))
    assert r == {"tittel": "Det viktigste først", "teller": "Del 2: 1 av 17", "vist": "1"}, r


@pytest.mark.parametrize("igjen", ["pageshow", "lasting"])
def test_aapner_seg_selv_hoeyst_en_gang_i_fanen(klient, tmp_path, igjen):  # noqa: F811
    """Gjennomgangen av 8.48 (M3): AK10 sier høyst én gang per fane. Ville
    feilet hvis omvisningen, som åpnet seg selv og ble lukket, åpnet seg selv
    igjen i samme fane når oversikten ble vist på nytt fra hurtigbufferen
    (pageshow) eller lastet på nytt, for eksempel uten
    skriv(…I_FANEN…) i start(). Da ville de tre gangene brukes opp i én økt."""
    html = klient.get("/").data.decode("utf-8")
    igjen_js = (
        'window.dispatchEvent(new PageTransitionEvent("pageshow", {persisted: true})); await vent(120);'
        if igjen == "pageshow"
        else "location.reload(); return;"
    )
    skriptet = f"""
      await vent(80);
      if (!sessionStorage.getItem("proeve-foerste")) {{
        const boks = document.querySelector(".omvisning");
        sessionStorage.setItem("proeve-foerste", JSON.stringify({{
          boks: Boolean(boks), teller: boks ? boks.querySelector(".omvisning-teller").textContent : null,
          vist: localStorage.getItem("ose-omvisning-demo")}}));
        if (boks) boks.querySelector(".omvisning-lukk").click();
        await vent(80);
        {igjen_js}
      }}
      ferdig({{foerste: JSON.parse(sessionStorage.getItem("proeve-foerste")),
              boks: Boolean(document.querySelector(".omvisning")),
              vist: localStorage.getItem("ose-omvisning-demo"),
              fanen: sessionStorage.getItem("ose-omvisning-i-fanen-demo")}});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", vist=None, bare_foerste_lasting=True))
    assert r == {
        "foerste": {"boks": True, "teller": "Del 1: 1 av 13", "vist": "1"},
        "boks": False,
        "vist": "1",
        "fanen": "1",
    }, r


@pytest.mark.parametrize(("shift", "ventet"), [(False, "Lukk"), (True, "Neste")])
def test_fokus_tilbake_til_knappen_etter_retningen(klient, tmp_path, shift, ventet):  # noqa: F811
    """Gjennomgangen av 8.48 (L1): fokus som går ut av boksen, settes tilbake
    på den første knappen etter Tab og på den siste etter Shift+Tab. Ville
    feilet med fokus på selve boksen, der Shift+Tab gikk i ring og knappene
    ikke kunne nås bakfra. I steg 1 kan «Tilbake» ikke trykkes."""
    html = klient.get("/").data.decode("utf-8")
    skriptet = f"""
      await vent(80);
      const tab = new KeyboardEvent("keydown", {{key: "Tab", shiftKey: {"true" if shift else "false"}, bubbles: true}});
      document.activeElement.dispatchEvent(tab);
      document.querySelector("header.stripe a.sideknapp").focus();
      await vent(30);
      const a = document.activeElement;
      ferdig({{fokus: a && a.tagName === "BUTTON" && a.closest(".omvisning") ? a.textContent : (a && a.className)}});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", i=0))
    assert r == {"fokus": ventet}, r


def _steg_3(klient) -> tuple[str, int]:  # noqa: F811
    html = klient.get("/").data.decode("utf-8")
    return html, next(j for j, s in enumerate(dataene(html)["steg"]) if s["nr"] == 3)


def test_hjelpen_i_steg_3_kan_brukes(klient, tmp_path):  # noqa: F811
    """Gjennomgangen av 8.48 (L8): hjelpen omvisningen selv åpner i steg 3,
    er unntaket fra fokusfella og fra trykkene som stoppes. Ville feilet hvis
    fokus ble revet ut av hjelpen, eller et trykk på «Lukk» i hjelpen ble
    stoppet."""
    html, i = _steg_3(klient)
    skriptet = (
        "await vent(120);"
        + STOPPES
        + """
      const felt = document.getElementById("hjelp-signalstyrke");
      const lukk = felt.querySelector("button.lukk");
      lukk.focus();
      await vent(30);
      ferdig({tittel: document.querySelector(".omvisning h2").textContent, aapen: felt.matches(":popover-open"),
              fokus: felt.contains(document.activeElement), trykk: proev(lukk, mus("click"))});
    """
    )
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", i=i))
    assert r == {"tittel": "Lurer du på noe? Se etter ?", "aapen": True, "fokus": True, "trykk": [True, True]}, r


def test_boksen_er_ikke_modal_for_skjermleseren_i_steg_3(klient, tmp_path):  # noqa: F811
    """Gjennomgangen av 8.48 (L4): med aria-modal="true" kan en skjermleser
    behandle alt utenfor boksen som borte, også hjelpen omvisningen åpner i
    steg 3. Ville feilet hvis boksen var modal i steg 3, ikke modal i
    valgsteget etter, eller fortsatt modal i steg 3 etter «Tilbake» dit."""
    html, i = _steg_3(klient)
    skriptet = """
      await vent(120);
      const modal = () => document.querySelector(".omvisning").getAttribute("aria-modal");
      const ut = {tre: modal()};
      document.querySelector(".omvisning .omvisning-neste").click();
      await vent(80);
      ut.valget = modal();
      document.querySelector(".omvisning .omvisning-tilbake").click();
      await vent(120);
      ut.tilbake = modal();
      ferdig(ut);
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", i=i))
    assert r == {"tre": "false", "valget": "true", "tilbake": "false"}, r
