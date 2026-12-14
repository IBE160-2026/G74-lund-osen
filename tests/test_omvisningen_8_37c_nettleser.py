"""Story 8.37c: omvisningen prøvd i nettleseren, ved 1366×768 og 1920×1080.

Del 6 (gruppen 07.12 kl. 17:55): boksen står fast nede til høyre, så det
ringede må ikke ligge under den. For hvert steg: ingen liten ring og ingen
del av en ring rundt en knapp eller et merke ligger under boksen; en stor ring
rundt en hel tabell kan gå under boksen nederst. Knappene står på samme sted i
alle steg (del 1, steg 2).

Som test_hjelpefeltet.py (story 8.0f): siden lages av Flasks testklient mot
demobasen i tmp_path og åpnes fra fila i Edge eller Chrome uten hode, uten
server og uten noe fra nettet (AD-8). Omvisningen går mellom sider, så hver
side åpnes for seg med omvisningen på det første steget der, og testskriptet
trykker «Neste» til siste steg på siden. Adressen siden har i appen, settes i
window.omvisningAdressen (hjelp.js). Finnes ingen nettleser, hoppes testene
over lokalt; i CI feiler de.
"""

import html as html_modul
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import omvisning
from test_hjelpefeltet import NETTLESER, STATIC, _side
from test_omvisningen_8_37c import dataene, demomal, klient  # noqa: F401


@pytest.fixture(autouse=True)
def _den_gamle_rekkefoelgen(monkeypatch):
    """Story 8.48: testene her gjelder den gamle rekkefølgen, 1–30, som
    settes tilbake med én linje i omvisning.py. Omvisningen i to deler
    prøves i test_omvisningen_i_to_deler_8_48.py og
    test_omvisningen_i_to_deler_8_48_nettleser.py."""
    monkeypatch.setattr(omvisning, "REKKEFOELGE", omvisning.GAMMEL_REKKEFOELGE)


pytestmark = pytest.mark.skipif(
    NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome å prøve omvisningen i"
)

STOERRELSENE = [(1366, 768), (1920, 1080)]
# Stegene med små ringer i delene (del 1–5).
MED_SMAA_RINGER = {3, 5, 8, 11, 14, 18, 24, 26, 27, 29}
# Svaret 09.12 kl. 01:35 på G8 (spørsmål 30): ved 768 px høyde får ikke alle
# de små ringene i steg 14 og 18 plass over boksen, og de som ikke får plass,
# tegnes ikke. Ingen andre steg, og ingen steg ved 1080 px, mister en ring.
# Gjennomgangen av rettingene (TH2): antallet som kan mangle, står ved steget:
# prikken i det tredje kortet i steg 14 og linja «… samlet» i steg 18.
# Story 8.42 (spørsmål 27, gruppens svar 11.12 kl. 11:20): «… samlet» og
# ringen synes i steg 18 (steg 17 før 8.39 delte steg 15 i to) ved alle
# størrelsene, også 1920 × 1080, så steg 18 mister ingen ring.
# U140 (gruppens svar 14.12 kl. 13:25, «Rettet, og flytt boksen»): boksen i
# steg 14 er bredere og lavere, så prikken i det tredje kortet får plass over
# den også ved 768 px høyde. Ingen steg mister en ring.
FAAR_IKKE_PLASS: dict[int, dict[int, int]] = {}
# Story 8.39 (spørsmål 20, svaret 11.12 kl. 13:45): stegene der boksen står
# øverst, så kursgrafen med navnene står under den. Funnet i testen av main
# 14.12 (svaret kl. 18:35, AK38 fra 8.44): bare under 640 px. Fra 640 px står
# boksen nede til høyre også i steg 15 og 16, så knappene ikke flytter seg.
OEVERST: set[int] = set()
OEVERST_UNDER_640 = {15, 16}


def _kjoer(html: str, mappe: Path, bredde: int, hoeyde: int, skript: str, foer: str) -> dict:
    """Som _kjoer i test_hjelpefeltet.py, med høyden på iframen."""
    assert NETTLESER, "ingen Edge eller Chrome å prøve omvisningen i, og CI krever det"
    if not (mappe / "static").exists():
        shutil.copytree(STATIC, mappe / "static")
        stil = mappe / "static" / "stil.css"
        stil.write_text(stil.read_text(encoding="utf-8").replace('url("/static/', 'url("'), encoding="utf-8")
    fil = mappe / f"side-{bredde}.html"
    fil.write_text(_side(html, skript, foer), encoding="utf-8")
    ramme = mappe / f"ramme-{bredde}.html"
    ramme.write_text(
        "<!doctype html><body style='margin:0'>"
        f"<iframe src='{fil.name}' style='border:0;width:{bredde}px;height:{hoeyde}px'></iframe>"
        "<script>addEventListener('message', (e) => { const pre = document.createElement('pre');"
        " pre.id = 'resultat'; pre.textContent = e.data; document.body.append(pre); });</script></body>",
        encoding="utf-8",
    )
    kommando = [
        NETTLESER,
        "--headless",
        "--disable-gpu",
        "--hide-scrollbars",
        "--no-first-run",
        "--no-default-browser-check",
        "--disable-background-networking",
        "--disable-component-update",
        "--disable-sync",
        "--disable-extensions",
        "--proxy-server=127.0.0.1:9",
        "--host-resolver-rules=MAP * ~NOTFOUND",
        f"--user-data-dir={mappe / f'profil-{bredde}'}",
        f"--window-size={bredde + 100},{hoeyde + 200}",
        "--virtual-time-budget=15000",
        "--dump-dom",
        ramme.as_uri(),
    ]
    if sys.platform.startswith("linux"):
        kommando.insert(1, "--no-sandbox")
    # Gjennomgangen av PR 1 (TH21) og PR 2 (TH14): 30 s per oppstart, så en
    # nettleser som henger, ikke bruker opp tiden CI-jobben har (25 min). En
    # oppstart tar 1-3 s når den virker.
    ut = subprocess.run(kommando, capture_output=True, text=True, encoding="utf-8", timeout=30)
    treff = re.search(r'<pre id="resultat">(.*?)</pre>', ut.stdout, re.DOTALL)
    assert treff, ut.stderr[-2000:]
    svar = json.loads(html_modul.unescape(treff.group(1)))
    assert svar.pop("bredde") == bredde, "siden ble ikke så bred som testen gjelder"
    assert svar.pop("skrift") is True, "skriftene fra appen ble ikke lastet"
    return svar


# Testskriptet: omvisningen startes på steget, og for hvert steg måles boksen,
# «Neste» og ringene. Så «Neste», til siste steg på siden.
SKRIPTET = """
  const ut = {steg: []};
  const r = (el) => { const x = el.getBoundingClientRect(); return [x.top, x.bottom, x.left, x.right]; };
  // Svaret 09.12 kl. 01:35 på G8 (TH2): det steget skal ringe med små ringer,
  // regnet her fra stegets velgere, ikke fra koden som tegner, med
  // [top, bottom, left, right] og om boksen dekker det.
  const maalene = (boks) => {
    const s = JSON.parse(document.getElementById("omvisning").dataset.steg)
      .find((x) => x.tittel === boks.querySelector("h2").textContent);
    const b = boks.getBoundingClientRect();
    const ut = [];
    for (const v0 of s.ringer || []) {
      let v = v0.startsWith("1:") ? v0.slice(2) : v0;
      // Steg 24 ringer ruta til aksjen i eksempelet ({symbol}).
      const symbol = (sessionStorage.getItem("ose-omvisning-aksje") || "").replace("/aksje/", "");
      v = v.split("{symbol}").join(symbol);
      const strek = v.startsWith("strek:");
      if (strek) v = v.slice(6);
      let el = Array.from(document.querySelectorAll(v)).filter((e) => e.getClientRects().length);
      if (v0.startsWith("1:")) el = el.slice(0, 1);
      for (const e of el) {
        const x = e.getBoundingClientRect();
        const m = [x.top, x.bottom, x.left, strek ? x.left + 6 : x.right];
        const under = m[2] < b.right && m[3] > b.left && m[0] < b.bottom && m[1] > b.top;
        // Steg 3 ringer bare spørsmålstegnene som står fritt i vinduet (del 1).
        if (s.handling === "hjelpen" && (m[0] < 0 || m[1] > innerHeight || under)) continue;
        // Svaret 09.12 kl. 11:12 på R3: utenfor vinduet etter rullingen.
        const ute = !under && (m[0] < 0 || m[1] > innerHeight);
        ut.push({m, under, ute});
      }
    }
    return ut;
  };
  window.dispatchEvent(new PageTransitionEvent("pageshow", {persisted: true}));
  await vent(80);
  for (let n = 0; n < ANTALL; n++) {
    const boks = document.querySelector(".omvisning");
    if (!boks) { ut.feil = "ingen boks ved steg " + n; break; }
    const neste = boks.querySelector(".omvisning-neste").getBoundingClientRect();
    ut.steg.push({
      tittel: boks.querySelector("h2").textContent,
      teller: boks.querySelector(".omvisning-teller").textContent,
      boks: r(boks),
      neste: [Math.round(innerWidth - neste.right), Math.round(innerHeight - neste.bottom)],
      smaa: Array.from(document.querySelectorAll(".omvisning-ring.liten")).map(r),
      store: Array.from(document.querySelectorAll(".omvisning-ring.stor, .omvisning-ring.kolonne-gul")).map(r),
      hoeyde: innerHeight,
      hjelp: document.querySelector(".hjelpevindu:popover-open") ? document.querySelector(".hjelpevindu:popover-open").id : null,
      venstre: document.documentElement.classList.contains("felt-venstre"),
      valget: sessionStorage.getItem("hjelpefelt-side"),
      knappen: boks.querySelector(".omvisning-neste").textContent,
      av: boks.querySelector(".omvisning-neste").disabled,
      lukk: boks.querySelector(".omvisning-lukk").hidden ? null : boks.querySelector(".omvisning-lukk").textContent,
      tabellen: document.querySelector("details.tallene") ? document.querySelector("details.tallene").open : null,
      bredest: document.documentElement.scrollWidth,
      panelet: document.getElementById("notatpanel") ? !document.getElementById("notatpanel").hidden : null,
      panelVenstre: document.documentElement.classList.contains("panel-venstre"),
      panelLagret: [localStorage.getItem("ose-notatpanel"), localStorage.getItem("ose-notatpanel-side")],
      maal: maalene(boks),
      rullet: scrollY,
      fokus: Boolean(document.activeElement && document.activeElement.closest(".omvisning")),
    });
    if (n < ANTALL - 1) { boks.querySelector(".omvisning-neste").click(); await vent(80); }
  }
  ferdig(ut);
"""


def _foer(adresse: str, i: int, aksjen: str) -> str:
    """Før skriptet: adressen siden har i appen, omvisningen på steg i, og at
    den alt har åpnet seg selv."""
    return (
        "<script>"
        f"window.omvisningAdressen = {json.dumps(adresse)};"
        # Story 8.44 (AK44): én nøkkel for hver versjon.
        "try { localStorage.setItem('ose-omvisning-demo', 'lukket'); localStorage.setItem('ose-omvisning-ekte', 'lukket');"
        f"sessionStorage.setItem('ose-omvisning', JSON.stringify({{i: {i}, retning: 1, adresse: {json.dumps(adresse)}}}));"
        "sessionStorage.setItem('ose-omvisning-hopp', '[]');"
        f"sessionStorage.setItem('ose-omvisning-aksje', {json.dumps(aksjen)});"
        "sessionStorage.removeItem('hjelpefelt-side'); } catch (e) {}"
        "</script>"
    )


def _overlapper(a, b) -> bool:
    return a[2] < b[3] - 0.5 and a[3] > b[2] + 0.5 and a[0] < b[1] - 0.5 and a[1] > b[0] + 0.5


# Sidene og stegene på dem, i rekkefølgen omvisningen går.
DELENE = [
    ("oversikt", [1, 2, 3, 4, 5, 6, 7]),
    ("sortert", [8]),
    ("oversikt", [9, 10, 11, 12]),
    # Story 8.39 (spørsmål 21): steg 15 er delt i to, og stegene etter har
    # ett nummer til.
    ("aksje", [13, 14, 15, 16, 17, 18, 19]),
    ("investorside", [20]),
    ("aksje", [21, 22]),
    ("boersometer", [23, 24, 25]),
    ("min_liste", [26, 27]),
    ("folg", [28, 29]),
    ("innstillinger", [30]),
]


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE)
@pytest.mark.parametrize("delen", range(len(DELENE)))
def test_ringene_og_knappene(klient, tmp_path, bredde, hoeyde, delen):  # noqa: F811
    """Del 6: ville feilet hvis en liten ring, eller en ring rundt en knapp
    eller et merke, lå under boksen, eller «Neste» flyttet seg mellom
    stegene. Del 1, steg 3: ville feilet hvis hjelpen ikke var åpen til
    venstre i steg 3, sto åpen etter steget, eller brukerens valg ble endret."""
    oversikten = klient.get("/").data.decode("utf-8")
    aksjen = dataene(oversikten)["aksjen"]
    symbol = aksjen.removeprefix("/aksje/")
    side, numrene = DELENE[delen]
    adresse = {
        "oversikt": "/",
        "sortert": omvisning.ADRESSE_SORTERT,
        "aksje": aksjen,
        "investorside": f"/investorside/{symbol}",
        "boersometer": "/boersometer",
        "min_liste": "/min-liste?vis=alle",
        "folg": "/folg",
        "innstillinger": "/innstillinger",
    }[side]
    html = klient.get(adresse).data.decode("utf-8")
    steg = dataene(html)["steg"]
    i = next(j for j, s in enumerate(steg) if s["nr"] == numrene[0])
    r = _kjoer(html, tmp_path, bredde, hoeyde, SKRIPTET.replace("ANTALL", str(len(numrene))), _foer(adresse, i, aksjen))
    assert "feil" not in r, r
    titlene = [s["tittel"] for s in steg if s["nr"] in numrene]
    assert [s["tittel"] for s in r["steg"]] == titlene
    for nr, s in zip(numrene, r["steg"], strict=True):
        assert s["teller"] == f"Steg {nr} av {omvisning.SISTE_STEG}", s
        for ring in s["smaa"]:
            assert not _overlapper(ring, s["boks"]), (nr, "liten ring under boksen", ring, s["boks"])
        # Steget ringer færre når det trengs, men aldri ingen: ellers ville
        # testen over bestått uten små ringer.
        if nr in MED_SMAA_RINGER:
            assert s["smaa"], (nr, "ingen små ringer")
        # G8 (TH2): hver liten ring steget har, er tegnet, utenom dem boksen
        # dekker i steg 14 ved 768 px høyde (steg 18 fra 8.42, spørsmål 27,
        # mister ingen ring). Ville feilet hvis en ring
        # manglet uten at boksen dekket den, eller boksen dekket en ring i et
        # annet steg eller ved 1080 px.
        under = [m for m in s["maal"] if m["under"]]
        # R3: en liten ring som ikke kommer i vinduet, tegnes ikke; i demoen
        # ved disse størrelsene kommer alle med.
        ute = [m for m in s["maal"] if m["ute"]]
        assert not ute, (nr, "liten ring utenfor vinduet", ute)
        assert len(s["smaa"]) == len(s["maal"]) - len(under), (nr, len(s["smaa"]), s["maal"])
        assert len(under) <= FAAR_IKKE_PLASS.get(hoeyde, {}).get(nr, 0), (nr, "ring som ikke får plass", under)
        for ring in s["store"]:
            # En stor ring rundt en hel tabell (høyere enn plassen over boksen)
            # kan gå under boksen nederst; en ring rundt noe mindre kan ikke.
            hel = ring[1] - ring[0] > s["boks"][0]
            assert hel or not _overlapper(ring, s["boks"]), (nr, "ring under boksen", ring, s["boks"])
        # Svaret 09.12 kl. 01:35 på G2 (TH1, som HE18 i 9.18): etter rullingen
        # står hver liten ring og hver ring rundt noe mindre enn en hel tabell
        # inne i vinduet, og en hel tabell begynner i vinduet.
        for ring in s["smaa"]:
            assert -0.5 <= ring[0] and ring[1] <= hoeyde + 0.5, (nr, "liten ring utenfor vinduet", ring)
        for ring in s["store"]:
            hel = ring[1] - ring[0] > s["boks"][0]
            assert -0.5 <= ring[0] <= hoeyde, (nr, "ring utenfor vinduet", ring)
            assert hel or ring[1] <= hoeyde + 0.5, (nr, "ring utenfor vinduet", ring)
        # G10: boksen har fokus i hvert steg, også etter at hjelpen i steg 3
        # er åpnet og lukket, så tastaturet når «Neste».
        assert s["fokus"], (nr, "fokus utenfor boksen")
    # HE18: det første steget ruller ikke siden.
    if 1 in numrene:
        assert r["steg"][numrene.index(1)]["rullet"] == 0, r["steg"][0]
    # Knappene står på samme sted i alle stegene på siden. Spørsmål 20 i 8.39
    # (svaret 11.12 kl. 13:45): i steg 15 og 16 står boksen øverst, med knappene
    # nederst i den.
    plassene = {tuple(s["neste"]) for nr, s in zip(numrene, r["steg"], strict=True) if nr not in OEVERST}
    assert len(plassene) == 1, [s["neste"] for s in r["steg"]]
    if 3 in numrene:
        tre = r["steg"][numrene.index(3)]
        assert tre["hjelp"] == "hjelp-signalstyrke" and tre["venstre"] is True, tre
        etter = r["steg"][numrene.index(3) + 1]
        assert etter["hjelp"] is None and etter["venstre"] is False and etter["valget"] is None, etter
    # AKF7c: siste steg har «Ferdig» og ingen «Lukk», de andre «Neste» og «Lukk».
    # Story 8.48 (instruksjonen 13.12 kl. 23:47, steg 2): «Neste» står på sin
    # plass også i det siste steget, og kan ikke trykkes, og «Ferdig» står på
    # plassen til «Lukk».
    for nr, s in zip(numrene, r["steg"], strict=True):
        siste = nr == max(x for _, d in DELENE for x in d)
        ventet = ("Neste", True, "Ferdig") if siste else ("Neste", False, "Lukk")
        assert (s["knappen"], s["av"], s["lukk"]) == ventet, (nr, s)
    # TH11: steg 26 har fire små ringer og ingen stor.
    if 26 in numrene:
        fem = r["steg"][numrene.index(26)]
        assert len(fem["smaa"]) == 4 and fem["store"] == [], fem
    if 27 in numrene:
        # Del 5, steg 27: panelet åpent til venstre i steget (fra 1056 px).
        seks = r["steg"][numrene.index(27)]
        assert seks["panelet"] is True and seks["panelVenstre"] is True, seks


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE)
def test_panelet_er_lukket_og_paa_brukerens_side_etter_steg_26(klient, tmp_path, bredde, hoeyde):  # noqa: F811
    """Del 5, steg 27: «Test: panelet er lukket og står på brukerens side i
    steget etter.» Steg 28 står på en annen side, så testen trykker «Lukk» i
    steg 27, som også forlater steget. Ville feilet hvis panelet sto åpent,
    sto til venstre, eller valgene i localStorage var endret."""
    oversikten = klient.get("/").data.decode("utf-8")
    aksjen = dataene(oversikten)["aksjen"]
    html = klient.get("/min-liste?vis=alle").data.decode("utf-8")
    steg = dataene(html)["steg"]
    i = next(j for j, s in enumerate(steg) if s["nr"] == 27)
    # Ingen «pageshow» her: panelskriptet laster siden på nytt når panelet
    # alt er satt inn, og omvisningen står på steg 27 fra start.
    skriptet = """
      await vent(80);
      const foer = !document.getElementById("notatpanel").hidden;
      document.querySelector(".omvisning .omvisning-lukk").click();
      await vent(80);
      ferdig({foer, etter: !document.getElementById("notatpanel").hidden,
              venstre: document.documentElement.classList.contains("panel-venstre"),
              lagret: [localStorage.getItem("ose-notatpanel"), localStorage.getItem("ose-notatpanel-side")]});
    """
    foer = _foer("/min-liste?vis=alle", i, aksjen).replace(
        "</script>", "try { localStorage.setItem('ose-notatpanel-side', 'hoeyre'); } catch (e) {}</script>"
    )
    r = _kjoer(html, tmp_path, bredde, hoeyde, skriptet, foer)
    assert r == {"foer": True, "etter": False, "venstre": False, "lagret": [None, "hoeyre"]}, r


@pytest.mark.parametrize("delen", [0, 3, 6, 7, 8, 9])
def test_boksen_ved_390_px(klient, tmp_path, delen):  # noqa: F811
    """Spørsmål 7 og 31 (stående regel 08.12 kl. 21:43): under 640 px står
    boksen i full bredde nederst, høyst halve vinduet høy, med «Neste» synlig.
    Ville feilet hvis boksen var bredere enn skjermen, høyere enn halve
    vinduet, eller knappene sto utenfor."""
    oversikten = klient.get("/").data.decode("utf-8")
    aksjen = dataene(oversikten)["aksjen"]
    side, numrene = DELENE[delen]
    adresse = {
        "oversikt": "/",
        "aksje": aksjen,
        "boersometer": "/boersometer",
        "min_liste": "/min-liste?vis=alle",
        "folg": "/folg",
        "innstillinger": "/innstillinger",
    }[side]
    html = klient.get(adresse).data.decode("utf-8")
    steg = dataene(html)["steg"]
    i = next(j for j, s in enumerate(steg) if s["nr"] == numrene[0])
    r = _kjoer(html, tmp_path, 390, 844, SKRIPTET.replace("ANTALL", str(len(numrene))), _foer(adresse, i, aksjen))
    assert "feil" not in r, r
    for nr, s in zip(numrene, r["steg"], strict=True):
        topp, bunn, venstre, hoeyre = s["boks"]
        # Gjennomgangen av PR 2 (TH12): i full bredde, nederst; i steg 15
        # øverst, og i steg 16 (spørsmål 20 og 21 i 8.39).
        assert abs(venstre) <= 0.5 and abs(hoeyre - 390) <= 0.5, s
        kanten = abs(topp) if nr in OEVERST_UNDER_640 else abs(bunn - s["hoeyde"])
        assert kanten <= 0.5 and bunn - topp <= s["hoeyde"] / 2 + 1, s
        assert s["neste"][0] >= 0 and s["neste"][1] >= 0, s


@pytest.mark.parametrize("aapen", [False, True])
@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE)
def test_steg_24_aapner_og_lukker_tabellen_brukeren_har_lukket(klient, tmp_path, bredde, hoeyde, aapen):  # noqa: F811
    """Gjennomgangen av PR 2 (AKF7a; akseptkriterium 14, spørsmål 11): ville
    feilet hvis steg 25 ikke åpnet tabellen brukeren har lukket, eller lot den
    stå åpen etterpå. Gjennomgangen av rettingene (AKF7): ville også feilet
    hvis steget lukket en tabell brukeren hadde åpen."""
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    html = klient.get("/boersometer").data.decode("utf-8")
    assert '<details class="tallene" open>' in html
    if not aapen:
        html = html.replace('<details class="tallene" open>', '<details class="tallene">')
    steg = dataene(html)["steg"]
    i = next(j for j, s in enumerate(steg) if s["nr"] == 25)
    skriptet = """
      await vent(80);
      const d = document.querySelector("details.tallene");
      const i_steget = d.open;
      document.querySelector(".omvisning .omvisning-lukk").click();
      await vent(80);
      ferdig({i_steget, etter: d.open});
    """
    r = _kjoer(html, tmp_path, bredde, hoeyde, skriptet, _foer("/boersometer", i, aksjen))
    assert r == {"i_steget": True, "etter": aapen}, r


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE)
def test_knappene_paa_samme_sted_i_hele_omvisningen(klient, tmp_path, bredde, hoeyde):  # noqa: F811
    """Spørsmål 32 (stående regel 08.12 kl. 21:43) og akseptkriterium 1: ville
    feilet hvis «Neste» sto et annet sted på én side enn på de andre. Delene
    kjøres etter hverandre, og plassen sammenlignes på tvers av dem."""
    oversikten = klient.get("/").data.decode("utf-8")
    aksjen = dataene(oversikten)["aksjen"]
    symbol = aksjen.removeprefix("/aksje/")
    plassene = set()
    for delen, (side, numrene) in enumerate(DELENE):
        adresse = {
            "oversikt": "/",
            "sortert": omvisning.ADRESSE_SORTERT,
            "aksje": aksjen,
            "investorside": f"/investorside/{symbol}",
            "boersometer": "/boersometer",
            "min_liste": "/min-liste?vis=alle",
            "folg": "/folg",
            "innstillinger": "/innstillinger",
        }[side]
        html = klient.get(adresse).data.decode("utf-8")
        steg = dataene(html)["steg"]
        i = next(j for j, s in enumerate(steg) if s["nr"] == numrene[0])
        mappe = tmp_path / f"del-{delen}"
        mappe.mkdir()
        r = _kjoer(
            html, mappe, bredde, hoeyde, SKRIPTET.replace("ANTALL", str(len(numrene))), _foer(adresse, i, aksjen)
        )
        # Spørsmål 20 og 21 i 8.39: steg 15 og 16, med boksen øverst, er unntaket.
        plassene |= {tuple(s["neste"]) for nr, s in zip(numrene, r["steg"], strict=True) if nr not in OEVERST}
    assert len(plassene) == 1, plassene
