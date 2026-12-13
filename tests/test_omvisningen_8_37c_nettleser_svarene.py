"""Story 8.37c: rettingene etter gruppens svar 09.12 kl. 01:35 (G1, G3, G4,
G9, G11 og G12 i gjennomgangen av PR 1) prøvd i nettleseren.

Som test_omvisningen_8_37c_nettleser.py: siden lages av Flasks testklient mot
demobasen i tmp_path og åpnes fra fila i Edge eller Chrome uten hode, uten
server og uten noe fra nettet (AD-8). Hvor omvisningen går, fanges i
window.omvisningGaa (hjelp.js), så siden blir stående. Finnes ingen
nettleser, hoppes testene over lokalt; i CI feiler de.
"""

import json
import os

import pytest

import app as app_modul
import omvisning
from test_hjelpefeltet import NETTLESER
from test_omvisningen_8_37c import _klient, dataene, demomal, ekte, ektemal, klient  # noqa: F401
from test_omvisningen_8_37c_nettleser import DELENE, SKRIPTET, _kjoer

pytestmark = pytest.mark.skipif(
    NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome å prøve omvisningen i"
)

BREDDE, HOEYDE = 1366, 768
ESC = 'document.activeElement.dispatchEvent(new KeyboardEvent("keydown", {key: "Escape", bubbles: true}));'


def _adressen(side: str, aksjen: str) -> str:
    return {
        "oversikt": "/",
        "sortert": omvisning.ADRESSE_SORTERT,
        "aksje": aksjen,
        "investorside": f"/investorside/{aksjen.removeprefix('/aksje/')}",
        "boersometer": "/boersometer",
        "min_liste": "/min-liste?vis=alle",
        "folg": "/folg",
        "innstillinger": "/innstillinger",
    }[side]


def _foer(
    adresse: str,
    *,
    steget: int | None = None,
    aksjen: str = "",
    vist: str | None = "ja",
    ekstra: str = "",
    hopp: list[int] | None = None,
) -> str:
    """Før skriptet: adressen, omvisningen på steget (indeksen) eller ikke i
    gang, om den har åpnet seg selv, og at testen fanger hvor den går."""
    tilstand = (
        f"sessionStorage.setItem('ose-omvisning', JSON.stringify({{i: {steget}, retning: 1, adresse: {json.dumps(adresse)}}}));"
        if steget is not None
        else "sessionStorage.removeItem('ose-omvisning');"
    )
    # Story 8.44 (AK44): én nøkkel for hver versjon; vist settes på begge.
    vist_ = (
        f"localStorage.setItem('ose-omvisning-demo', {json.dumps(vist)});"
        f"localStorage.setItem('ose-omvisning-ekte', {json.dumps(vist)});"
        if vist
        else ""
    )
    return (
        "<script>"
        f"window.omvisningAdressen = {json.dumps(adresse)};"
        "window.gikk = []; window.omvisningGaa = (a) => window.gikk.push(a);"
        "try { localStorage.removeItem('ose-omvisning-demo'); localStorage.removeItem('ose-omvisning-ekte');"
        f"{vist_}{tilstand}"
        f"sessionStorage.setItem('ose-omvisning-hopp', {json.dumps(json.dumps(hopp or []))});"
        "sessionStorage.removeItem('ose-omvisning-mangler');"
        f"sessionStorage.setItem('ose-omvisning-aksje', {json.dumps(aksjen)});"
        "sessionStorage.removeItem('hjelpefelt-side');"
        f"{ekstra} }} catch (e) {{}}"
        "</script>"
    )


def _indeksen(html: str, nr: int) -> int:
    return next(j for j, s in enumerate(dataene(html)["steg"]) if s["nr"] == nr)


# Viser steget med indeksen i på nytt, som en side fra hurtigbufferen.
VIS_PAA_NYTT = """
  const visPaaNytt = async (i, adresse) => {
    sessionStorage.setItem("ose-omvisning", JSON.stringify({i, retning: 1, adresse}));
    window.dispatchEvent(new PageTransitionEvent("pageshow", {persisted: true}));
    await vent(80);
  };
  const aapen = () => { const f = document.querySelector(".hjelpevindu:popover-open"); return f ? f.id : null; };
"""


def test_g1_tom_oversikt_aapner_seg_ikke_selv(monkeypatch, tmp_path):
    """Svaret på G1 (BL1, ECH1): ville feilet hvis omvisningen åpnet seg selv
    på oversikten uten aksjer, eller husket at den var vist."""
    monkeypatch.delenv(app_modul.I_DEMO, raising=False)
    html = _klient(monkeypatch).get("/").data.decode("utf-8")
    skriptet = """
      await vent(80);
      ferdig({boks: Boolean(document.querySelector(".omvisning")), vist: localStorage.getItem("ose-omvisning-ekte"),
              knapp: Boolean(document.querySelector(".omvisning-start:not([hidden])"))});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", vist=None))
    assert r == {"boks": False, "vist": None, "knapp": False}, r


@pytest.mark.parametrize(
    ("adresse", "vist", "forventet"),
    [
        ("/", None, (True, "1")),
        ("/", "2", (True, "3")),
        ("/", "3", (False, "3")),
        ("/", "lukket", (False, "lukket")),
        ("/", "ja", (False, "ja")),
        ("/?vis=min", None, (False, None)),
    ],
)
def test_th4_aapner_seg_selv_foerste_gang_og_husker_det(klient, tmp_path, adresse, vist, forventet):  # noqa: F811
    """G12 (TH4, akseptkriterium 18): ville feilet hvis omvisningen ikke
    åpnet seg selv første gang på oversikten uten valg, ikke husket det,
    eller åpnet seg på oversikten med et valg. Story 8.44 (AK44, gruppens
    svar 12.12 kl. 17:55): de tre første gangene, talt i demoen for seg, og
    ikke etter «Lukk» eller siste steg. Navnet på testen står fra 8.37c."""
    html = klient.get(adresse).data.decode("utf-8")
    skriptet = """
      await vent(80);
      const boks = document.querySelector(".omvisning");
      ferdig({boks: Boolean(boks), tittel: boks ? boks.querySelector("h2").textContent : null,
              vist: localStorage.getItem("ose-omvisning-demo")});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer(adresse, vist=vist))
    assert (r["boks"], r["vist"]) == forventet, r
    if r["boks"]:
        assert r["tittel"] == "Velkommen til OSE Signal", r


def test_th3_starten_fra_et_valg_gaar_til_oversikten(klient, tmp_path):  # noqa: F811
    """G12 (TH3, spørsmål 18): ville feilet hvis «Omvisning» på oversikten
    med «Min liste» valgt startet der, ikke på oversikten uten valg."""
    html = klient.get("/?vis=min").data.decode("utf-8")
    # Omvisningen leser tilstanden etter at siden er lastet (setTimeout i
    # hjelp.js), så testen venter før den trykker.
    skriptet = """
      await vent(80);
      document.querySelector(".omvisning-start").click();
      await vent(80);
      ferdig({gikk: window.gikk, steget: JSON.parse(sessionStorage.getItem("ose-omvisning")),
              boks: Boolean(document.querySelector(".omvisning"))});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/?vis=min"))
    assert r == {"gikk": ["/"], "steget": {"i": 0, "retning": 1, "adresse": "/"}, "boks": False}, r


def test_th5_steg_8_setter_sorteringen_tilbake(klient, tmp_path):  # noqa: F811
    """G12 (TH5, akseptkriterium 11, spørsmål 18): ville feilet hvis
    «Lukk», Esc, «Neste» eller «Tilbake» i steg 8 lot tabellen stå sortert."""
    adresse = omvisning.ADRESSE_SORTERT
    html = klient.get(adresse).data.decode("utf-8")
    i = _indeksen(html, 8)
    skriptet = (
        VIS_PAA_NYTT
        + f"""
      const ut = {{}};
      const handlingene = {{
        Lukk: () => document.querySelector(".omvisning .omvisning-lukk").click(),
        Esc: () => {{ {ESC} }},
        Neste: () => document.querySelector(".omvisning .omvisning-neste").click(),
        Tilbake: () => document.querySelector(".omvisning .omvisning-tilbake").click(),
      }};
      for (const [navn, gjoer] of Object.entries(handlingene)) {{
        window.gikk = [];
        await visPaaNytt({i}, {json.dumps(adresse)});
        const tittel = document.querySelector(".omvisning h2").textContent;
        gjoer();
        await vent(80);
        ut[navn] = [tittel, window.gikk];
      }}
      ferdig(ut);
    """
    )
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer(adresse, steget=i))
    tittel = dataene(html)["steg"][i]["tittel"]
    assert r == {navn: [tittel, ["/"]] for navn in ("Lukk", "Esc", "Neste", "Tilbake")}, r


@pytest.mark.parametrize("valget", ["venstre", "hoeyre"])
def test_th6_steg_3_holder_brukerens_valg(klient, tmp_path, valget):  # noqa: F811
    """G12 (TH6, akseptkriterium 10): ville feilet hvis «Tilbake», «Lukk»
    eller Esc i steg 3 lot hjelpen stå åpen, eller endret siden brukeren
    hadde valgt for hjelpen. Gjennomgangen av rettingene (ECH8): ville feilet
    hvis «?» i tabellen fikk fokus etter «Lukk» eller Esc, ikke knappen
    «Omvisning», eller fokuset forlot boksen etter «Tilbake»."""
    html = klient.get("/").data.decode("utf-8")
    i = _indeksen(html, 3)
    skriptet = (
        VIS_PAA_NYTT
        + f"""
      const ut = {{}};
      const handlingene = {{
        Tilbake: () => document.querySelector(".omvisning .omvisning-tilbake").click(),
        Lukk: () => document.querySelector(".omvisning .omvisning-lukk").click(),
        Esc: () => {{ {ESC} }},
      }};
      for (const [navn, gjoer] of Object.entries(handlingene)) {{
        await visPaaNytt({i}, "/");
        const i_steget = [aapen(), document.documentElement.classList.contains("felt-venstre")];
        gjoer();
        await vent(80);
        ut[navn] = {{i_steget, hjelp: aapen(), venstre: document.documentElement.classList.contains("felt-venstre"),
                    valget: sessionStorage.getItem("hjelpefelt-side"),
                    boks: Boolean(document.querySelector(".omvisning")),
                    fokus: document.activeElement.closest(".omvisning") ? "boksen"
                      : document.activeElement.matches(".omvisning-start") ? "Omvisning"
                      : document.activeElement.tagName}};
      }}
      ferdig(ut);
    """
    )
    foer = _foer("/", steget=i, ekstra=f"sessionStorage.setItem('hjelpefelt-side', {json.dumps(valget)});")
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, foer)
    for navn, boks, fokus in (("Tilbake", True, "boksen"), ("Lukk", False, "Omvisning"), ("Esc", False, "Omvisning")):
        assert r[navn] == {
            "i_steget": ["hjelp-signalstyrke", True],
            "hjelp": None,
            "venstre": valget == "venstre",
            "valget": valget,
            "boks": boks,
            "fokus": fokus,
        }, (navn, r[navn])


def test_g4_esc_i_et_hjelpevindu_lukker_bare_vinduet(klient, tmp_path):  # noqa: F811
    """Svaret på G4 (BL2, ECH6): ville feilet hvis Esc i et hjelpevindu
    brukeren selv har åpnet, også lukket omvisningen."""
    html = klient.get("/").data.decode("utf-8")
    i = _indeksen(html, 5)
    skriptet = (
        VIS_PAA_NYTT
        + f"""
      await vent(80);
      document.querySelector('button.hjelpeknapp[popovertarget="hjelp-signalstyrke"]').click();
      await vent(80);
      const foer = aapen();
      {ESC}
      await vent(80);
      const etter = [aapen(), Boolean(document.querySelector(".omvisning"))];
      {ESC}
      await vent(80);
      ferdig({{foer, etter, til_slutt: Boolean(document.querySelector(".omvisning"))}});
    """
    )
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", steget=i))
    assert r == {"foer": "hjelp-signalstyrke", "etter": [None, True], "til_slutt": False}, r


TELLEREN = """
  await vent(80);
  const ut = [];
  for (let n = 0; n < ANTALL; n++) {
    const boks = document.querySelector(".omvisning");
    ut.push([boks.querySelector("h2").textContent, boks.querySelector(".omvisning-teller").textContent]);
    if (n < ANTALL - 1) { boks.querySelector(".omvisning-neste").click(); await vent(80); }
  }
  ferdig({ut, mangler: sessionStorage.getItem("ose-omvisning-mangler")});
"""


def test_g3_telleren_teller_bare_stegene_som_vises(klient, tmp_path):  # noqa: F811
    """Svaret på G3 (BL3, AKF1, ECH5): uten «Børsdagen kort fortalt» hoppes
    steg 9 over. Ville feilet hvis telleren gikk fra «Steg 8» til «Steg 10»,
    eller glemte steget på neste side."""
    html = klient.get("/").data.decode("utf-8").replace('id="boersdagen-kort-fortalt"', 'id="borte"')
    steg = dataene(html)["steg"]
    i = _indeksen(html, 9)
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, TELLEREN.replace("ANTALL", "3"), _foer("/", steget=i))
    titlene = [next(s["tittel"] for s in steg if s["nr"] == nr) for nr in (10, 11, 12)]
    antall = len(steg) - 1
    assert r["ut"] == [[t, f"Steg {n} av {antall}"] for t, n in zip(titlene, (9, 10, 11), strict=True)], r
    assert json.loads(r["mangler"]) == [9], r
    # På aksjesiden, med steg 9 husket som manglende.
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    side = klient.get(aksjen).data.decode("utf-8")
    foer = _foer(aksjen, steget=_indeksen(side, 13), aksjen=aksjen).replace(
        "sessionStorage.removeItem('ose-omvisning-mangler');", "sessionStorage.setItem('ose-omvisning-mangler', '[9]');"
    )
    r = _kjoer(side, tmp_path / "aksje", BREDDE, HOEYDE, TELLEREN.replace("ANTALL", "1"), foer)
    assert r["ut"][0][1] == f"Steg 12 av {antall}", r


@pytest.mark.parametrize("delen", [0, 1])
def test_g9_ingen_sidelengs_rulling_ved_390_px(klient, tmp_path, delen):  # noqa: F811
    """Svaret på G9 (ECH2): ville feilet hvis ringene rundt celler i
    tabellen, som ruller sidelengs på smal skjerm, gjorde hele siden bredere
    enn vinduet i steg 1–8. Gjennomgangen av rettingene (TH3): ville også
    feilet hvis steg 2 og 7 ikke ringet noe i tabellen, eller en ring der
    gikk utenfor tabellen sidelengs."""
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    side, numrene = DELENE[delen]
    adresse = _adressen(side, aksjen)
    html = klient.get(adresse).data.decode("utf-8")
    skriptet = f"""
      await vent(80);
      const ut = [];
      for (let n = 0; n < {len(numrene)}; n++) {{
        const boks = document.querySelector(".omvisning");
        const t = document.querySelector("#aksjene").getBoundingClientRect();
        const ringene = Array.from(document.querySelectorAll(".omvisning-ring")).map((el) => {{
          const x = el.getBoundingClientRect();
          return [x.left, x.right, el.classList.contains("liten") ? "liten" : "stor"];
        }});
        ut.push([boks.querySelector("h2").textContent, document.documentElement.scrollWidth,
                 document.documentElement.clientWidth, ringene, [t.left, t.right]]);
        if (n < {len(numrene) - 1}) {{ boks.querySelector(".omvisning-neste").click(); await vent(80); }}
      }}
      ferdig({{ut}});
    """
    r = _kjoer(html, tmp_path, 390, 844, skriptet, _foer(adresse, steget=_indeksen(html, numrene[0]), aksjen=aksjen))
    assert len(r["ut"]) == len(numrene), r
    titlene = {s["nr"]: s["tittel"] for s in dataene(html)["steg"]}
    for tittel, bredest, bredde, ringene, tabellen in r["ut"]:
        assert bredest <= bredde, (tittel, bredest, bredde)
        for venstre, hoeyre, _ in ringene:
            assert hoeyre - venstre > 0 and venstre >= -0.5 and hoeyre <= bredde + 0.5, (tittel, venstre, hoeyre)
        # Steg 2 og 7 ringer bare noe i tabellen: ringen går rundt det som
        # synes i den, med luften rundt (8 px).
        if tittel in (titlene[2], titlene[7]):
            assert ringene, (tittel, "ingen ring")
            for venstre, hoeyre, _ in ringene:
                assert venstre >= tabellen[0] - 8.5 and hoeyre <= tabellen[1] + 8.5, (tittel, venstre, hoeyre, tabellen)


@pytest.mark.parametrize("bredde", [1056, 1366])
def test_g11_og_r4_steg_3_med_panelet_aapent(klient, tmp_path, bredde):  # noqa: F811
    """Svaret på G11 (ECH4) og svaret 09.12 kl. 11:12 på R4 (BL1, ECH6): ville
    feilet hvis hjelpen i steg 3 sto til høyre over «Mine notater», hvis siden
    ga plass til to felt (hjelpen og panelet), eller hvis panelet ikke sto til
    venstre under hjelpen i steget og til høyre igjen etterpå."""
    html = klient.get("/").data.decode("utf-8")
    i = _indeksen(html, 3)
    skriptet = """
      await vent(80);
      const maal = () => {
        const felt = document.querySelector(".hjelpevindu:popover-open");
        const panel = document.getElementById("notatpanel");
        const st = getComputedStyle(document.body);
        const p = panel.getBoundingClientRect();
        return {hjelp: felt ? felt.id : null, hjelpHoeyre: felt ? felt.getBoundingClientRect().right : null,
                panelVenstre: p.left, panelHoeyre: p.right, panelet: !panel.hidden,
                plass: parseFloat(st.paddingLeft) + parseFloat(st.paddingRight), bredde: innerWidth,
                hoved: document.querySelector("main").getBoundingClientRect().width};
      };
      const i_steget = maal();
      document.querySelector(".omvisning .omvisning-neste").click();
      await vent(80);
      ferdig({i_steget, etter: {...maal(),
              lagret: [localStorage.getItem("ose-notatpanel"), localStorage.getItem("ose-notatpanel-side")]}});
    """
    foer = _foer(
        "/",
        steget=i,
        ekstra="localStorage.setItem('ose-notatpanel', 'ja'); localStorage.setItem('ose-notatpanel-side', 'hoeyre');",
    )
    r = _kjoer(html, tmp_path, bredde, HOEYDE, skriptet, foer)
    s, e = r["i_steget"], r["etter"]
    assert s["hjelp"] == "hjelp-signalstyrke" and s["panelet"] is True, r
    # Hjelpen og panelet står begge til venstre, hjelpen over panelet.
    assert s["hjelpHoeyre"] <= s["bredde"] / 2 and s["panelHoeyre"] <= s["bredde"] / 2, r
    # Plass til ett felt (432 px), så hovedfeltet har resten av bredden.
    assert s["plass"] == 432 and s["hoved"] >= s["bredde"] - 432 - 1 - 32, r
    assert e["hjelp"] is None and e["panelet"] is True and e["panelHoeyre"] >= e["bredde"] - 17, r
    assert e["lagret"] == ["ja", "hoeyre"], r


# Merkene i boksen som demoen ikke har noe å fylle med, så raden faller bort
# («Mangler et tall, faller linja bort»). Alle andre må treffe siden. Den
# ekte versjonen kjøres også (gjennomgangen av rettingene, TH5), så en
# klasse som får nytt navn i malen, fanges der.
UTEN_I_DEMOEN = {
    # Steg 9: teksten om dagen i demoen er skrevet for hånd (8.35), så
    # «Laget av KI» står ikke, og heller ikke raden om det.
    "#boersdagen-kort-fortalt .merke-ki:not(.for-haand)",
    # Steg 17: demoen har ingen dag regnet i ettertid.
    "#signalet-dag-for-dag li.dag.ettertid",
    # Story 8.38 (R4): linja om aksjer uten tall står bare når noen mangler.
    ".tallforklaring",
    # Story 8.38 (AK43): ingen aksje under grensen på oversikten i testbasene.
    ".utenformerke",
    # Svaret på S9 og ECH10: begge testbasene har full liste, så «+ Følg en
    # aksje» står ikke, og kortet faller bort.
    "#dine-egne-aksjer a.knapp.hoved",
}


# Testbasen for den ekte versjonen har demoens tall uten demomerket, så de
# samme to mangler der. At klassene står i malene, vokter
# test_th5_klassene_i_unntakene_staar_i_malene.
UTEN_I_DEN_EKTE = UTEN_I_DEMOEN


@pytest.mark.parametrize("versjon", ["klient", "ekte"])
@pytest.mark.parametrize("delen", range(len(DELENE)))
def test_th7_merkene_i_boksen_treffer_siden(request, tmp_path, delen, versjon):
    """G12 (TH7, akseptkriterium 6): ville feilet hvis en velger i
    data-krever, data-tekst-fra eller data-klon ikke traff noe på siden, så
    raden forsvant stille fra boksen, for eksempel når en klasse i malen fikk
    nytt navn."""
    klient = request.getfixturevalue(versjon)  # noqa: F811
    oversikten = dataene(klient.get("/").data.decode("utf-8"))
    aksjen, hopp = oversikten["aksjen"], oversikten["hopp"]
    side, numrene = DELENE[delen]
    numrene = [nr for nr in numrene if nr not in hopp]
    if not numrene:
        pytest.skip("eksempelet hopper over alle stegene i delen")
    adresse = _adressen(side, aksjen)
    html = klient.get(adresse).data.decode("utf-8")
    skriptet = f"""
      await vent(80);
      const stegene = JSON.parse(document.getElementById("omvisning").dataset.steg);
      const ut = [];
      for (let n = 0; n < {len(numrene)}; n++) {{
        const boks = document.querySelector(".omvisning");
        const s = stegene.find((x) => x.tittel === boks.querySelector("h2").textContent);
        const tolket = new DOMParser().parseFromString(s.html || "", "text/html");
        const velgerne = [];
        // Svaret på S9: en kopi med reserve kan mangle på siden.
        for (const el of tolket.querySelectorAll("[data-krever], [data-tekst-fra], [data-klon]:not([data-klon-reserve])")) {{
          velgerne.push(el.dataset.krever || el.dataset.tekstFra || el.dataset.klon);
        }}
        ut.push([s.nr, velgerne.filter((v) => !document.querySelector(v))]);
        if (n < {len(numrene) - 1}) {{ boks.querySelector(".omvisning-neste").click(); await vent(80); }}
      }}
      ferdig({{ut}});
    """
    r = _kjoer(
        html,
        tmp_path,
        BREDDE,
        HOEYDE,
        skriptet,
        _foer(adresse, steget=_indeksen(html, numrene[0]), aksjen=aksjen, hopp=hopp),
    )
    assert [nr for nr, _ in r["ut"]] == numrene, r
    unntak = UTEN_I_DEMOEN if versjon == "klient" else UTEN_I_DEN_EKTE
    for nr, mangler in r["ut"]:
        assert set(mangler) <= unntak, (nr, mangler)


# --- PR 2: svarene kl. 01:35 på G13, G14, G18, G19 og G20 ----------------------

PANELET = """
  await vent(80);
  const panel = document.getElementById("notatpanel");
  const rot = document.documentElement;
  const tilstand = () => ({
    aapent: !panel.hidden, venstre: rot.classList.contains("panel-venstre"),
    lagret: [localStorage.getItem("ose-notatpanel"), localStorage.getItem("ose-notatpanel-side")],
  });
  const boks = document.querySelector(".omvisning");
  const b = boks.getBoundingClientRect();
  const p = panel.getBoundingClientRect();
  const i_steget = {...tilstand(), tittel: boks.querySelector("h2").textContent,
    dekker: !panel.hidden && p.left < b.right && p.right > b.left && p.top < b.bottom && p.bottom > b.top,
    fast: Array.from(document.querySelectorAll(".omvisning-ring.stor")).some((r) => r.style.position === "fixed"),
    smaa: document.querySelectorAll(".omvisning-ring.liten").length, gikk: window.gikk.slice()};
  HANDLING
  await vent(80);
  ferdig({i_steget, etter: {...tilstand(), gikk: window.gikk, boks: Boolean(document.querySelector(".omvisning"))}});
"""
LUKK = 'document.querySelector(".omvisning .omvisning-lukk").click();'
NESTE = 'document.querySelector(".omvisning .omvisning-neste").click();'


def _panelsiden(klienten, aapent: str | None, side: str) -> tuple[str, str]:
    aksjen = dataene(klienten.get("/").data.decode("utf-8"))["aksjen"]
    html = klienten.get("/min-liste?vis=alle").data.decode("utf-8")
    lagret = f"localStorage.setItem('ose-notatpanel', {json.dumps(aapent)});" if aapent else ""
    foer = _foer(
        "/min-liste?vis=alle",
        steget=_indeksen(html, 27),
        aksjen=aksjen,
        ekstra=f"localStorage.removeItem('ose-notatpanel'); {lagret}"
        f"localStorage.setItem('ose-notatpanel-side', {json.dumps(side)});",
    )
    return html, foer


def test_g13_steg_26_lagrer_ikke_at_panelet_er_aapent(klient, tmp_path):  # noqa: F811
    """Svaret på G13 (BL1, ECH1): ville feilet hvis steg 26 lot «åpent» stå
    i localStorage mens steget vises, så en ny lasting, en lenke eller
    Tilbake lot panelet stå åpent på alle sider etterpå."""
    html, foer = _panelsiden(klient, None, "hoeyre")
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, PANELET.replace("HANDLING", LUKK), foer)
    assert r["i_steget"]["aapent"] is True and r["i_steget"]["lagret"] == [None, "hoeyre"], r
    assert r["etter"]["aapent"] is False and r["etter"]["lagret"] == [None, "hoeyre"], r


@pytest.mark.parametrize("handling", ["Lukk", "Neste"])
def test_g14_steg_26_med_panelet_aapent_fra_foer(klient, tmp_path, handling):  # noqa: F811
    """Svaret på G14 (ECH2, TH3), godtatt som bygget i svaret 09.12 kl. 11:12
    på R2: ville feilet hvis et panel som alt var åpent til høyre, ikke ble
    ringet, ble dekket av boksen, eller ble lukket eller flyttet for godt av
    steget, med «Lukk» eller «Neste»."""
    html, foer = _panelsiden(klient, "ja", "hoeyre")
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, PANELET.replace("HANDLING", LUKK if handling == "Lukk" else NESTE), foer)
    s = r["i_steget"]
    assert s["aapent"] and s["venstre"] and s["fast"] and not s["dekker"], r
    gikk, boks = ([], False) if handling == "Lukk" else (["/folg"], True)
    assert r["etter"] == {"aapent": True, "venstre": False, "lagret": ["ja", "hoeyre"], "gikk": gikk, "boks": boks}, r


@pytest.mark.parametrize("side", ["hoeyre", "venstre"])
def test_g20_th2_neste_fra_steg_26(klient, tmp_path, side):  # noqa: F811
    """G20 (TH2, akseptkriterium 15): ville feilet hvis «Neste» fra steg 26
    til «Følg en aksje» lot panelet stå åpent, på venstre side, eller endret
    valgene i localStorage."""
    html, foer = _panelsiden(klient, None, side)
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, PANELET.replace("HANDLING", NESTE), foer)
    assert r["i_steget"]["aapent"] and r["i_steget"]["venstre"], r
    assert r["etter"]["gikk"] == ["/folg"], r
    assert (r["etter"]["aapent"], r["etter"]["venstre"], r["etter"]["lagret"]) == (
        False,
        side == "venstre",
        [None, side],
    )


def test_g20_th4_steg_26_smalere_enn_1056(klient, tmp_path):  # noqa: F811
    """G20 (TH4, spørsmål 6): ville feilet hvis steg 26 smalere enn 1056 px
    fulgte lenken «Mine notater», åpnet panelet, eller ikke ringet knappen."""
    html, foer = _panelsiden(klient, None, "hoeyre")
    r = _kjoer(html, tmp_path, 1000, HOEYDE, PANELET.replace("HANDLING", NESTE), foer)
    s = r["i_steget"]
    assert s["tittel"] == "Mine notater: alltid for hånden" and s["gikk"] == [] and not s["aapent"], r
    assert s["smaa"] >= 1, r
    assert r["etter"]["gikk"] == ["/folg"] and r["etter"]["lagret"] == [None, "hoeyre"], r


def test_g18_et_steg_som_mangler_paa_boersometeret_telles_ikke(klient, tmp_path):  # noqa: F811
    """Svaret på G18 (følger G1 og G3): uten kartet hoppes steg 24 over, og
    telleren går fra 23 til 24, ikke til 25 (steg 23, 22 og 24 før spørsmål
    21 i 8.39)."""
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    html = klient.get("/boersometer").data.decode("utf-8").replace('class="kart"', 'class="borte"')
    steg = dataene(html)["steg"]
    assert 'class="borte"' in html
    foer = _foer("/boersometer", steget=_indeksen(html, 23), aksjen=aksjen)
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, TELLEREN.replace("ANTALL", "2"), foer)
    antall = len(steg) - 1
    tjuefire = next(s["tittel"] for s in steg if s["nr"] == 25)
    assert r["ut"][1] == [tjuefire, f"Steg 24 av {antall}"], r
    assert json.loads(r["mangler"]) == [24], r


@pytest.mark.parametrize(("bredde", "hoeyde"), [(1366, 768), (1920, 1080)])
def test_g19_ringene_paa_folg_i_den_ekte_versjonen(ekte, tmp_path, bredde, hoeyde):  # noqa: F811
    """Svaret på G19 (følger G2): ville feilet hvis en liten ring i steg 27
    eller 28 i den ekte versjonen sto utenfor vinduet etter rullingen."""
    aksjen = dataene(ekte.get("/").data.decode("utf-8"))["aksjen"]
    html = ekte.get("/folg").data.decode("utf-8")
    skriptet = SKRIPTET.replace("ANTALL", "2")
    r = _kjoer(html, tmp_path, bredde, hoeyde, skriptet, _foer("/folg", steget=_indeksen(html, 28), aksjen=aksjen))
    assert "feil" not in r and len(r["steg"]) == 2, r
    for s in r["steg"]:
        for ring in s["smaa"]:
            assert -0.5 <= ring[0] and ring[1] <= hoeyde + 0.5, (s["tittel"], ring)
        assert len(s["smaa"]) == len([m for m in s["maal"] if not m["under"]]), s


# Svaret 09.12 kl. 11:12 på R3: en liten ring som ikke kommer i vinduet, tegnes
# ikke, så aksjesiden ved 390 px (steg 14) er ikke lenger et unntak.
@pytest.mark.parametrize("delen", range(len(DELENE)))
def test_ech4_de_smaa_ringene_staar_i_vinduet_ved_390_px(klient, tmp_path, delen):  # noqa: F811
    """Gjennomgangen av rettingene (ECH4), G2 ved 390 × 844: ville feilet
    hvis en liten ring sto utenfor vinduet eller under boksen etter
    rullingen på telefonen."""
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    side, numrene = DELENE[delen]
    adresse = _adressen(side, aksjen)
    html = klient.get(adresse).data.decode("utf-8")
    skriptet = SKRIPTET.replace("ANTALL", str(len(numrene)))
    r = _kjoer(html, tmp_path, 390, 844, skriptet, _foer(adresse, steget=_indeksen(html, numrene[0]), aksjen=aksjen))
    assert "feil" not in r and len(r["steg"]) == len(numrene), r
    for s in r["steg"]:
        for ring in s["smaa"]:
            assert -0.5 <= ring[0] and ring[1] <= s["hoeyde"] + 0.5, (s["tittel"], "utenfor vinduet", ring)
            assert ring[1] <= s["boks"][0] + 0.5, (s["tittel"], "under boksen", ring, s["boks"])


@pytest.mark.parametrize("handling", ["Lukk", "Flytt"])
def test_ech7_det_brukeren_gjoer_med_panelet_i_steg_26_staar(klient, tmp_path, handling):  # noqa: F811
    """Gjennomgangen av rettingene (ECH7): ville feilet hvis valget brukeren
    gjorde med panelet i steg 26 («Lukk» eller «Flytt» i panelet), ble skrevet
    over med valget fra før steget når omvisningen gikk videre."""
    html, foer = _panelsiden(klient, "ja", "hoeyre" if handling == "Lukk" else "venstre")
    knappen = "button.panellukk" if handling == "Lukk" else "button.panelflytt"
    gjoer = f'document.querySelector("#notatpanel {knappen}").click(); await vent(80); ' + LUKK
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, PANELET.replace("HANDLING", gjoer), foer)
    if handling == "Lukk":
        assert (r["etter"]["aapent"], r["etter"]["lagret"]) == (False, [None, "hoeyre"]), r
    else:
        # Panelet sto til venstre fra før og i steget; «Flytt» der flytter det
        # til høyre, og det valget står etter steget.
        assert (r["etter"]["aapent"], r["etter"]["venstre"], r["etter"]["lagret"]) == (True, False, ["ja", "hoeyre"]), r


def test_th5_symbolet_i_steg_23(klient, tmp_path):  # noqa: F811
    """Gjennomgangen av rettingene (TH5): ville feilet hvis symbolet til
    eksempelet ikke ble fylt inn i steg 23 («for eksempel , for å gå …»)."""
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    html = klient.get("/boersometer").data.decode("utf-8")
    skriptet = """
      await vent(80);
      const el = document.querySelector(".omvisning .omvisning-symbol");
      ferdig({symbol: el ? el.textContent : null, tittel: document.querySelector(".omvisning h2").textContent});
    """
    r = _kjoer(
        html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/boersometer", steget=_indeksen(html, 24), aksjen=aksjen)
    )
    assert r["symbol"] == aksjen.removeprefix("/aksje/"), r


# --- Svarene 09.12 kl. 11:12 på R3 og R5 -------------------------------------

RINGEN_RUNDT_MERKET = """
  await vent(80);
  const merket = document.querySelector("#foelgbare .utenformerke");
  const m = merket.getBoundingClientRect();
  const rad = Array.from(document.querySelectorAll("#foelgbare tr")).indexOf(merket.closest("tr"));
  const smaa = Array.from(document.querySelectorAll(".omvisning-ring.liten")).map((el) => el.getBoundingClientRect());
  ferdig({tittel: document.querySelector(".omvisning h2").textContent, rad, hoeyde: innerHeight,
          rundt: smaa.some((x) => x.left <= m.left && x.right >= m.right && x.top <= m.top && x.bottom >= m.bottom),
          smaa: smaa.map((x) => [x.top, x.bottom])});
"""


def test_r3_ringen_rundt_utenfor_maalingen_i_demoen(klient, tmp_path):  # noqa: F811
    """Svaret på R3: ville feilet hvis steg 28 i demoen ikke ringet det
    første «Utenfor målingen», som står i rad 4, etter rullingen."""
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    html = klient.get("/folg").data.decode("utf-8")
    r = _kjoer(
        html, tmp_path, BREDDE, HOEYDE, RINGEN_RUNDT_MERKET, _foer("/folg", steget=_indeksen(html, 29), aksjen=aksjen)
    )
    assert r["tittel"] == "Følg en aksje med ett trykk" and r["rundt"] is True, r


@pytest.fixture
def langt_nede(demomal, monkeypatch):  # noqa: F811
    """Demobasen i tmp_path med 40 oppdiktede aksjer som omsettes mye, så det
    første «Utenfor målingen» står langt nede i lista (svaret på R3, AKF6)."""
    import shutil
    import sqlite3

    import app as app_modul
    import ferdige_lister
    from lagring_sqlite import demo_sti

    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(demomal, sti)
    tilkobling = sqlite3.connect(sti)
    try:
        maalt = tilkobling.execute("SELECT max(maalt), max(fra), max(til) FROM omsetning").fetchone()
        for n in range(40):
            kode = f"TEST{n:02d}"
            tilkobling.execute("INSERT INTO boersliste (kode, navn) VALUES (?, ?)", (kode, f"Testselskap {n:02d}"))
            # Bransjen fra tabellen i ferdige_lister, ikke fra aksje, som er
            # aksjene appen følger.
            monkeypatch.setitem(ferdige_lister.BRANSJE, kode, "Energi")
            tilkobling.execute(
                "INSERT INTO omsetning (symbol, maalt, fra, til, handelsdager, dager_uten_volum, rader_uten_tall, "
                "median_omsetning, feil) VALUES (?, ?, ?, ?, 63, 0, 0, ?, NULL)",
                (kode, *maalt, 900_000_000.0 - n),
            )
        tilkobling.commit()
    finally:
        tilkobling.close()
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    return _klient(monkeypatch)


@pytest.mark.parametrize(("bredde", "hoeyde"), [(1366, 768), (1920, 1080)])
def test_r3_merket_langt_nede_gir_ingen_ring_utenfor_vinduet(langt_nede, tmp_path, bredde, hoeyde):
    """Svaret på R3 (og AKF6): med det første «Utenfor målingen» langt nede
    ville testen feilet hvis en liten ring i steg 28 sto utenfor vinduet."""
    aksjen = dataene(langt_nede.get("/").data.decode("utf-8"))["aksjen"]
    html = langt_nede.get("/folg").data.decode("utf-8")
    r = _kjoer(
        html, tmp_path, bredde, hoeyde, RINGEN_RUNDT_MERKET, _foer("/folg", steget=_indeksen(html, 29), aksjen=aksjen)
    )
    assert r["rad"] >= 40, r
    for topp, bunn in r["smaa"]:
        assert -0.5 <= topp and bunn <= r["hoeyde"] + 0.5, r
    assert r["rundt"] is False, r


def test_r5_foelg_paa_en_rad_lukker_omvisningen(klient, tmp_path):  # noqa: F811
    """Svaret på R5: ville feilet hvis omvisningen fortsatte på
    /folg?kode=… etter «Følg» på en rad i steg 28, så den hoppet videre til
    Innstillinger."""
    svar = klient.post("/fjern", data={"symbol": "HAVR", "tilbake": "oversikten"})
    assert svar.status_code == 303
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    folg = klient.get("/folg").data.decode("utf-8")
    i = _indeksen(folg, 29)
    import re

    kode = re.search(r'href="/folg\?kode=([A-Z0-9-]+)"', folg).group(1)
    adresse = f"/folg?kode={kode}"
    html = klient.get(adresse).data.decode("utf-8")
    foer = _foer(
        adresse,
        aksjen=aksjen,
        ekstra=(
            f"sessionStorage.setItem('ose-omvisning', JSON.stringify({{i: {i}, retning: 1, adresse: '/folg', nr: 29}}));"
        ),
    )
    skriptet = """
      await vent(80);
      ferdig({boks: Boolean(document.querySelector(".omvisning")), gikk: window.gikk,
              steget: sessionStorage.getItem("ose-omvisning")});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, foer)
    assert r == {"boks": False, "gikk": [], "steget": None}, r


# --- Gjennomgangen 13.12, M3 (TH2): gangene telles for hver versjon (AK44) -----


@pytest.mark.parametrize(("versjonen", "den_andre"), [("ekte", "demo"), ("demo", "ekte")])
def test_m3_bare_tellingen_for_versjonen_oeker(request, tmp_path, versjonen, den_andre):
    """Gruppens svar 13.12 kl. 13:02 (M3): ville feilet hvis den ekte
    versjonen talte med demoens nøkkel, for eksempel med
    O.vistNoekkel("demo") i hjelp.js, eller endret nøkkelen til den andre
    versjonen. Den ekte versjonen har aksjer her, så omvisningen åpner seg."""
    k = request.getfixturevalue("klient" if versjonen == "demo" else "ekte")
    html = k.get("/").data.decode("utf-8")
    assert f'data-versjon="{versjonen}"' in html
    skriptet = """
      await vent(80);
      ferdig({boks: Boolean(document.querySelector(".omvisning")),
              demo: localStorage.getItem("ose-omvisning-demo"), ekte: localStorage.getItem("ose-omvisning-ekte")});
    """
    foer = _foer("/", vist=None, ekstra=f"localStorage.setItem('ose-omvisning-{den_andre}', '2');")
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, foer)
    assert r == {"boks": True, versjonen: "1", den_andre: "2"}, r


# --- Gjennomgangen 13.12, M4 (TH3): Lukk, Esc og Ferdig skriver «lukket» (AK44) --


@pytest.mark.parametrize("handlingen", ["Lukk", "Esc"])
def test_m4_lukk_og_esc_skriver_lukket(klient, tmp_path, handlingen):  # noqa: F811
    """Gruppens svar 13.12 kl. 13:02 (M4): ville feilet hvis «Lukk» eller Esc
    ikke skrev «lukket» i nøkkelen, for eksempel med avslutt() i stedet for
    lukket() i tast(). Omvisningen har åpnet seg selv én gang før, og åpner
    seg selv nå."""
    html = klient.get("/").data.decode("utf-8")
    gjoer = 'document.querySelector(".omvisning .omvisning-lukk").click();' if handlingen == "Lukk" else ESC
    skriptet = f"""
      await vent(80);
      const aapnet = Boolean(document.querySelector(".omvisning"));
      const foer = localStorage.getItem("ose-omvisning-demo");
      {gjoer}
      await vent(80);
      ferdig({{aapnet, foer, boks: Boolean(document.querySelector(".omvisning")),
              etter: localStorage.getItem("ose-omvisning-demo")}});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", vist="1"))
    assert r == {"aapnet": True, "foer": "2", "boks": False, "etter": "lukket"}, r


def test_m4_ferdig_paa_siste_steg_skriver_lukket(klient, tmp_path):  # noqa: F811
    """M4: ville feilet hvis siste steg eller «Ferdig» ikke skrev «lukket», så
    omvisningen åpnet seg selv igjen etter at brukeren hadde gått gjennom
    den."""
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    stegene = dataene(klient.get("/").data.decode("utf-8"))["steg"]
    siste = stegene[-1]
    adresse = siste["adresse"] or _adressen(siste["side"], aksjen)
    html = klient.get(adresse).data.decode("utf-8")
    i = len(dataene(html)["steg"]) - 1
    skriptet = """
      await vent(80);
      const knappen = document.querySelector(".omvisning .omvisning-ferdig");
      const foer = localStorage.getItem("ose-omvisning-demo");
      if (knappen) knappen.click();
      await vent(80);
      ferdig({ferdig: Boolean(knappen), foer, boks: Boolean(document.querySelector(".omvisning")),
              etter: localStorage.getItem("ose-omvisning-demo")});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer(adresse, steget=i, aksjen=aksjen, vist="1"))
    assert r == {"ferdig": True, "foer": "lukket", "boks": False, "etter": "lukket"}, r


def test_m4_knappen_omvisning_teller_ikke(klient, tmp_path):  # noqa: F811
    """M4: ville feilet hvis knappen «Omvisning» talte som en gang omvisningen
    åpnet seg selv, eller tok bort «lukket»."""
    html = klient.get("/").data.decode("utf-8")
    skriptet = """
      await vent(80);
      const foer = Boolean(document.querySelector(".omvisning"));
      document.querySelector(".omvisning-start").click();
      await vent(80);
      ferdig({foer, boks: Boolean(document.querySelector(".omvisning")),
              etter: localStorage.getItem("ose-omvisning-demo")});
    """
    for vist in ("3", "lukket"):
        mappe = tmp_path / vist
        mappe.mkdir()
        r = _kjoer(html, mappe, BREDDE, HOEYDE, skriptet, _foer("/", vist=vist))
        assert r == {"foer": False, "boks": True, "etter": vist}, (vist, r)


# --- Gjennomgangen 13.12, ECH6: Tilbake midt i omvisningen åpner den ikke ------


def _steg_paa_aksjesiden(klient) -> tuple[str, int]:  # noqa: F811
    oversikten = klient.get("/").data.decode("utf-8")
    aksjen = dataene(oversikten)["aksjen"]
    i = next(j for j, s in enumerate(dataene(oversikten)["steg"]) if s["side"] == "aksje")
    return aksjen, i


def test_ech6_tilbake_til_oversikten_midt_i_omvisningen(klient, tmp_path):  # noqa: F811
    """Gjennomgangen 13.12 (ECH6, lav): ville feilet hvis omvisningen, som var
    i gang på aksjesiden, startet på nytt fra steg 1 og brukte opp en gang
    når brukeren gikk tilbake til oversikten, som før."""
    aksjen, i = _steg_paa_aksjesiden(klient)
    html = klient.get("/").data.decode("utf-8")
    tilstand = json.dumps({"i": i, "retning": 1, "adresse": aksjen})
    foer = _foer(
        "/", vist="1", aksjen=aksjen, ekstra=f"sessionStorage.setItem('ose-omvisning', {json.dumps(tilstand)});"
    )
    skriptet = """
      await vent(80);
      const foerst = Boolean(document.querySelector(".omvisning"));
      // Tilbake en gang til, som en side fra hurtigbufferen.
      window.dispatchEvent(new PageTransitionEvent("pageshow", {persisted: true}));
      await vent(80);
      ferdig({foerst, siden: Boolean(document.querySelector(".omvisning")),
              vist: localStorage.getItem("ose-omvisning-demo")});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, foer)
    assert r == {"foerst": False, "siden": False, "vist": "1"}, r


# --- Gjennomgangen 13.12, ECH7: uten lagring åpner omvisningen seg ikke selv ----


def test_ech7_uten_lagring_aapner_den_seg_ikke_selv(klient, tmp_path):  # noqa: F811
    """Gjennomgangen 13.12 (ECH7, lav): ville feilet hvis omvisningen åpnet
    seg selv når nettleseren ikke kan lagre, som før: da husket den bare i
    minnet for siden, og åpnet seg hver gang oversikten ble lastet. Knappen
    «Omvisning» virker fortsatt."""
    html = klient.get("/").data.decode("utf-8")
    # Gjennomgangen 14.12 (TH6): bare localStorage er blokkert, så testen
    # viser at det er den omvisningen prøver, ikke sessionStorage.
    blokkert = (
        "const _skriv = Storage.prototype.setItem;"
        "Storage.prototype.setItem = function (k, v) {"
        " if (this === window.localStorage) throw new DOMException('blokkert', 'SecurityError');"
        " return _skriv.call(this, k, v); };"
    )
    skriptet = """
      await vent(80);
      const selv = Boolean(document.querySelector(".omvisning"));
      document.querySelector(".omvisning-start").click();
      await vent(80);
      ferdig({selv, knappen: Boolean(document.querySelector(".omvisning"))});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", vist=None, ekstra=blokkert))
    assert r == {"selv": False, "knappen": True}, r


# --- Gjennomgangen 14.12, ECH7: fanen husker demoen og den ekte versjonen hver for seg --


def test_ech7_fanen_husker_hver_versjon_for_seg(ekte, tmp_path):  # noqa: F811
    """Gjennomgangen 14.12 (ECH7, lav, vinduets valg: nøkkel per versjon):
    ville feilet hvis omvisningen i den ekte versjonen ikke åpnet seg selv i
    en fane der demoen alt hadde vist den, fordi flagget fra ECH6 i
    gjennomgangen 13.12 var felles for begge. Nøklene demoen skriver, før og
    etter rettingen, står i fanen."""
    html = ekte.get("/").data.decode("utf-8")
    demoen = (
        "sessionStorage.setItem('ose-omvisning-i-fanen', '1');"
        "sessionStorage.setItem('ose-omvisning-i-fanen-demo', '1');"
    )
    skriptet = """
      await vent(80);
      ferdig({selv: Boolean(document.querySelector(".omvisning")),
              ekte: sessionStorage.getItem("ose-omvisning-i-fanen-ekte")});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", vist=None, ekstra=demoen))
    assert r == {"selv": True, "ekte": "1"}, r


def test_th5_knappen_omvisning_skriver_flagget_i_fanen(klient, tmp_path):  # noqa: F811
    """Gjennomgangen 14.12 (TH5): ville feilet hvis gaaTil() ikke skrev
    flagget for fanen når et steg vises, så omvisningen startet med knappen
    kunne åpne seg selv igjen etter Tilbake. Omvisningen er lukket, så bare
    knappen åpner den, og oppstarten skriver ikke flagget."""
    html = klient.get("/").data.decode("utf-8")
    skriptet = """
      await vent(80);
      const foer = sessionStorage.getItem("ose-omvisning-i-fanen-demo");
      document.querySelector(".omvisning-start").click();
      await vent(80);
      ferdig({foer, boks: Boolean(document.querySelector(".omvisning")),
              etter: sessionStorage.getItem("ose-omvisning-i-fanen-demo")});
    """
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, skriptet, _foer("/", vist="lukket"))
    assert r == {"foer": None, "boks": True, "etter": "1"}, r
