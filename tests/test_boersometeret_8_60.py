"""Story 8.60: tre rettinger på Børsometeret (spec-8-60-boersometeret.md,
gruppens svar 28.12 kl. 19:24 på E1–E7).

Testene bruker demobasen, laget i tmp_path av fixturen i conftest.py, som
flytter BASE_STI. Ingen nett og ingen henting.
"""

import json
import os
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

import pytest

import app as app_modul
from lagring_sqlite import demo_sti
from test_hjelpefeltet import NETTLESER, _kjoer

ROT = Path(__file__).resolve().parent.parent
HJELPEN = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")

SISTE = "/boersometer"
PERIODE = "/boersometer?periode=1-uke"
ANNEN_DAG = "/boersometer?periode=velg&dag=2026-10-05"


@pytest.fixture(autouse=True)
def fast_klokke(monkeypatch):
    # Som i test_demo.py: datoene på sidene avhenger ikke av året testen kjøres.
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc))


@pytest.fixture(scope="module")
def mal(tmp_path_factory):
    import demo

    sti = tmp_path_factory.mktemp("demomal") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    return sti


@pytest.fixture
def klient(mal, monkeypatch):
    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(mal, sti)
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    return app_modul.app.test_client()


def _html(klient, sti: str) -> str:
    svar = klient.get(sti)
    assert svar.status_code == 200, sti
    return svar.get_data(as_text=True)


def _tekst(html: str) -> str:
    return re.sub(r"[ \t\r\n]+", " ", re.sub(r"<[^>]+>", "", html)).strip()


# --- Gruppens ønske 29.12 kl. 22:37: tallene i «Volum mot vanlig» under hverandre


def test_volumet_og_ordet_staar_i_samme_celle(klient):
    """Ville feilet hvis tallet og ordet ble delt på to celler, eller hvis
    mellomrommet mellom dem falt bort for skjermleseren."""
    tabellen = _html(klient, SISTE).split('<table class="boersometertabell">', 1)[1].split("</table>", 1)[0]
    cellene = [_tekst(re.findall(r"<td.*?</td>", rad, re.S)[2]) for rad in tabellen.split("<tr")[1:] if "<td" in rad]
    assert "0,82 (under vanlig)" in cellene, cellene
    assert all(re.fullmatch(r"\d+,\d\d \((under vanlig|vanlig|høyt)\)|–", celle) for celle in cellene), cellene


VOLUMET = r"""
const ut = [];
for (const celle of document.querySelectorAll('table.boersometertabell tbody td:nth-child(3)')) {
  const gang = document.createTreeWalker(celle, NodeFilter.SHOW_TEXT);
  let node; do { node = gang.nextNode(); } while (!node.data.trim());
  const start = node.data.search(/\S/), slutt = node.data.trimEnd().length, omraade = document.createRange();
  omraade.setStart(node, start); omraade.setEnd(node, slutt);
  const tall = omraade.getBoundingClientRect(), c = celle.getBoundingClientRect(), luft = parseFloat(getComputedStyle(celle).paddingRight);
  const ordet = celle.querySelector('.volumord');
  let o = null;
  if (ordet) { const b = document.createRange(); b.selectNodeContents(ordet); o = b.getBoundingClientRect(); }
  ut.push({tekst: node.data.trim(), ord: ordet && ordet.textContent, hoeyre: tall.right, topp: tall.top,
    venstre: tall.left - c.left, ordvenstre: o && o.left, ordhoeyde: o && o.height, ordtopp: o && o.top,
    inne: !o || o.right <= c.right - luft + 0.5, sifre: getComputedStyle(node.parentElement).fontVariantNumeric});
}
ferdig({ruter: ut, siden: document.documentElement.scrollWidth, vinduet: innerWidth});
"""


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("bredde", [1280, 761, 390])
@pytest.mark.parametrize("adresse", [SISTE, ANNEN_DAG])
def test_tallene_i_volumkolonnen_staar_under_hverandre(klient, tmp_path, adresse, bredde):
    """Målt i Edge eller Chrome. Ville feilet hvis tallene flyttet seg etter
    lengden på ordet, hvis ordene ikke begynte under hverandre, eller hvis
    ordet ble brutt eller gikk ut av cella."""
    svar = _kjoer(_html(klient, adresse), tmp_path, bredde, VOLUMET)
    r = svar["ruter"]
    med_ord = [x for x in r if x["ord"]]
    assert len(r) == 18 and {x["ord"] for x in med_ord} == {"(under vanlig)", "(vanlig)", "(høyt)"}, r
    # Streken for en aksje uten tall står også under tallene.
    assert max(x["hoeyre"] for x in r) - min(x["hoeyre"] for x in r) < 0.5, r
    assert max(x["ordvenstre"] for x in med_ord) - min(x["ordvenstre"] for x in med_ord) < 0.5, r
    assert all(2 <= x["ordvenstre"] - x["hoeyre"] <= 8 for x in med_ord), r
    assert all(x["inne"] and x["venstre"] >= 0 and abs(x["ordtopp"] - x["topp"]) < 4 for x in med_ord), r
    assert len({round(x["ordhoeyde"]) for x in med_ord}) == 1, r
    assert {x["sifre"] for x in r} == {"tabular-nums"}, r
    assert svar["siden"] <= svar["vinduet"], svar


# --- E3: «under vanlig» i stedet for «lavt» ----------------------------------


def test_volumordet_under_1_er_under_vanlig(klient):
    """T6. Ville feilet hvis ordet i tabellen eller for skjermleseren fortsatt
    var «lavt», eller hvis de to andre ordene ble endret."""
    from boersometer import HOEY, LAV, VANLIG, VOLUMORD

    assert VOLUMORD == {LAV: "under vanlig", VANLIG: "vanlig", HOEY: "høyt"}
    html = _html(klient, SISTE)
    tabellen = html.split('<table class="boersometertabell">', 1)[1].split("</table>", 1)[0]
    ordene = re.findall(r'([\d,]+) <span class="volumord">\(([^)]+)\)</span>', tabellen)
    under = [(tall, ord_) for tall, ord_ in ordene if float(tall.replace(",", ".")) < 1]
    assert under and all(ord_ == "under vanlig" for _, ord_ in under), under
    kartet = html.split('<div class="kart"', 1)[1].split('<details class="tallene"', 1)[0]
    # Skjermleseren får ordet i hver rute, med de samme tilfellene som tabellen.
    assert kartet.count(", volum under vanlig</span>") == len(under)
    assert not re.search(r"\blavt\b", html, re.I)


def test_hjelpen_sier_under_vanlig():
    """T9 (regel 19). Ville feilet hvis docs/hjelp.md fortsatt sa «lavt under 1»."""
    assert (
        "«Volum mot vanlig» har to desimaler: under vanlig når det er under 1, vanlig fra 1 til og med 1,5 "
        "og høyt over 1,5" in HJELPEN
    )
    assert "lavt under 1" not in HJELPEN


# --- E4: forklaringen «Rammen» -----------------------------------------------

RAMMEN = (
    "Rammen Tykk, mørk ramme rundt ruta: 2 av 3. Tykk, gul ramme: 3 av 3. Rammen viser signalet siste børsdag, "
    "også i en periode. Velger du en annen dag, står bare den gule, ved aksjene med 3 av 3 siste børsdag. "
    "Ringen rundt styrken i ruta viser det samme for siste børsdag, som i tabellen på oversikten."
)


def _rammen(html: str) -> str:
    return _tekst("<strong>Rammen</strong>" + html.split("<strong>Rammen</strong>", 1)[1].split("</li>", 1)[0])


@pytest.mark.parametrize("adresse", [SISTE, PERIODE, ANNEN_DAG])
def test_rammen_sier_det_samme_en_annen_dag(klient, adresse):
    """T12. Ville feilet hvis forklaringen fortsatt sa «også en annen dag»,
    eller var en annen siste børsdag, i en periode eller en annen dag."""
    rammen = _rammen(_html(klient, adresse))
    assert rammen.startswith(RAMMEN), rammen
    assert "også en annen dag" not in rammen


# --- E5: «Uten ramme» bare siste børsdag og i en periode ---------------------


@pytest.mark.parametrize(("adresse", "staar"), [(SISTE, True), (PERIODE, True), (ANNEN_DAG, False)])
def test_uten_ramme_staar_ikke_en_annen_dag(klient, adresse, staar):
    """T12 og E5. Ville feilet hvis «Uten ramme: 0 av 3 eller 1 av 3.» sto en
    annen dag, der en aksje med 2 av 3 siste børsdag heller ikke har ramme,
    eller hvis setningen manglet siste børsdag eller i en periode."""
    rammen = _rammen(_html(klient, adresse))
    assert ("Uten ramme: 0 av 3 eller 1 av 3." in rammen) is staar, rammen
    # Setningen om tabellen er som før.
    tabellen = "Tabellen under viser de samme aksjene" if staar else "Tabellen under har gul strek ved aksjene"
    assert tabellen in rammen


@pytest.mark.parametrize(("adresse", "staar"), [(SISTE, True), (PERIODE, True), (ANNEN_DAG, False)])
def test_hjelpen_om_rammen_har_bare_den_gule_en_annen_dag(klient, adresse, staar):
    """X1 (gruppens svar 29.12 kl. 21:20). Ville feilet hvis «?» sa at 2 av 3
    siste børsdag gir mørk ramme, eller hvem som er uten ramme, en annen dag,
    der bare den gule rammen står, eller hvis radene manglet ellers."""
    vinduet = _tekst(_html(klient, adresse).split('id="hjelp-boersometer"', 1)[1].split('id="hjelp-', 1)[0])
    assert "siste børsdag: gul ramme" in vinduet, vinduet
    assert ("siste børsdag: mørk ramme" in vinduet) is staar, vinduet
    assert ("uten ramme: 0 av 3 eller 1 av 3" in vinduet) is staar, vinduet


# --- E1: styrken under eller ved siden av endringen, regnet for hver rute ----

STIL = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
KLASSENE = ("bredest", "bred", "smal", "smalest")


def _rute(styrke, endring=1.23, symbol="SGNT", **valg):
    from boersometer import Rute
    from kursdata import Aksje

    return Rute(Aksje(symbol, f"{symbol}.OL", symbol, "Industri"), endring, 1.0, styrke, None, **valg)


def _klassene(html: str, symbol: str) -> list[str]:
    return (
        re.search(rf'<a class="rute ([^"]*)"[^>]*>\s*<span class="ticker">{symbol}</span>', html, re.S).group(1).split()
    )


def test_styrken_staar_ved_siden_av_endringen_i_en_lav_rute():
    """T1. Ville feilet hvis en lav, bred rute fortsatt manglet styrken, eller
    hvis 90 × 50 px fikk den uten plass noen av stedene."""
    from boersometer import UNDER, VED, styrkelinje, styrkeplass

    # Under når høyden holder, ellers på linja med endringen.
    assert styrkeplass(_rute(1), 176, 58) == UNDER and styrkelinje(_rute(1), 176, 58)
    assert styrkeplass(_rute(1), 176, 50) == VED and styrkelinje(_rute(1), 176, 50)
    assert styrkeplass(_rute(1), 90, 50) is None and not styrkelinje(_rute(1), 90, 50)
    # Ringen og rammen gjør linja høyere og bredere.
    assert styrkeplass(_rute(2), 176, 58) == VED and styrkeplass(_rute(2), 176, 55) is None
    assert styrkeplass(_rute(1), 176, 55) == VED and styrkeplass(_rute(2), 130, 58) is None


def test_styrken_under_endringen_regnes_for_ruta_selv():
    """T2. Ville feilet med grensen 81 × 75 for alle rutene, som er regnet for
    ringen og rammen, eller hvis en rute med dem fikk styrken uten plass."""
    from boersometer import UNDER, styrkeplass

    assert styrkeplass(_rute(1), 76, 120) == UNDER
    assert styrkeplass(_rute(0), 76, 120) == UNDER
    assert styrkeplass(_rute(2), 76, 120) is None
    assert styrkeplass(_rute(2), 81, 120) == UNDER
    # Under går foran ved siden av når begge får plass.
    assert styrkeplass(_rute(1), 176, 100) == UNDER


def test_en_lengre_endring_trenger_mer_plass():
    """E1 b: plassen regnes for hver rute. Ville feilet hvis bredden av
    endringen var den samme for +1,23 % og -112,34 %."""
    from boersometer import VED, styrkeplass

    smalest = next(b for b in range(60, 300) if styrkeplass(_rute(1), b, 50) == VED)
    assert styrkeplass(_rute(1, endring=-112.34), smalest, 50) is None
    assert styrkeplass(_rute(1, endring=-112.34), smalest + 20, 50) == VED


def test_de_minste_rutene_viser_ikke_styrken():
    """Ville feilet hvis en rute på nivå 0, der bare fargen står, fikk styrken."""
    from boersometer import styrkeplass

    assert styrkeplass(_rute(1), 300, 39) is None
    assert styrkeplass(_rute(1), 49, 200) is None


def test_sgnt_viser_1_av_3_ved_1280_px(klient):
    """T3. Ville feilet hvis SGNT, som er lav og bred ved 1280 px, manglet
    styrken fordi grensen var regnet for ringen og rammen, som den ikke har,
    eller, i det smalere kartet, fordi den står på nivå 1."""
    klasser = _klassene(_html(klient, SISTE), "SGNT")
    assert "styrke-bredest" in klasser, klasser
    assert "nivaa-bred-1" in klasser and "styrke-bred" in klasser, klasser


def test_ved_n_staar_bare_med_styrke_n_i_smaa_ruter(klient):
    """Ville feilet hvis klassen for linja sto uten styrken, eller i en rute på
    nivå 3 eller 4, der styrken har sin egen plass."""
    antall = 0
    for adresse in (SISTE, PERIODE, ANNEN_DAG):
        for klasser in re.findall(r'<a class="rute ([^"]*)"', _html(klient, adresse)):
            klasser = klasser.split()
            for k in KLASSENE:
                if f"ved-{k}" in klasser:
                    antall += 1
                    assert f"styrke-{k}" in klasser, klasser
                    assert f"nivaa-{k}-1" in klasser or f"nivaa-{k}-2" in klasser, klasser
    assert antall


def test_plassen_er_regnet_fra_stilen():
    """T4. Ville feilet hvis skriften på nivå 1, mellomrommet, ringen eller
    oppstillingen i stil.css ble endret uten styrkeplass."""
    import boersometer as b

    for k in KLASSENE:
        liten = re.search(rf"\.rute\.nivaa-{k}-1 > \.endring \{{([^}}]*)\}}", STIL).group(1)
        assert f"font-size: {b.LITENSKRIFT}px" in liten and "line-height: 1.2" in liten, k
        ved = re.search(rf"\.rute\.ved-{k} \{{([^}}]*)\}}", STIL).group(1)
        assert "display: grid" in ved and '"ticker ticker" "endring styrke"' in ved, k
        assert f"gap: {b.RUTEGAP}px {b.VEDMELLOM}px" in ved, k
        assert f".rute.nivaa-{k}-1:not(.styrke-{k}) > .styrke" in STIL, k
    pille = re.search(r"^\.pille \{([^}]*)\}", STIL, re.M).group(1)
    over, side = (float(v) * 16 for v in re.search(r"padding: ([\d.]+)rem ([\d.]+)rem", pille).groups())
    assert (over, side) == pytest.approx((b.PILLELUFT_OVER, b.PILLELUFT))
    ingen = re.search(r"\.rute\.trinn-ingen \{([^}]*)\}", STIL).group(1)
    assert f"border: {b.TOMKANT}px solid" in ingen


def test_en_gul_rute_en_annen_dag_er_uendret():
    """T5, vokter: styrken står bare sammen med merket, altså ikke i små ruter
    (svaret 04.11 kl. 20:53 og 20:56)."""
    from boersometer import styrkelinje

    gul = _rute(1, siste_styrke=3, er_siste=False)
    assert gul.ramme == "gul"
    assert not styrkelinje(gul, 176, 58) and not styrkelinje(gul, 125, 105)
    assert styrkelinje(_rute(1, siste_styrke=2, er_siste=False), 176, 58)


MAAL = r"""
const ut = [];
for (const rute of document.querySelectorAll('.kart .rute')) {
  const r = rute.getBoundingClientRect(), s = rute.querySelector(':scope > .styrke'), e = rute.querySelector(':scope > .endring');
  if (!s) continue;
  const a = s.getBoundingClientRect(), b = e.getBoundingClientRect();
  if (a.width <= 1 || b.width <= 1) continue;
  const kant = parseFloat(getComputedStyle(rute).borderLeftWidth);
  ut.push({symbol: rute.querySelector('.ticker').textContent, tekst: s.textContent, b: r.width, h: r.height,
    ved: Math.abs((a.top + a.bottom) / 2 - (b.top + b.bottom) / 2) < 3 && a.left >= b.right,
    inne: a.left >= r.left + kant && a.right <= r.right - kant + 0.5 && a.top >= r.top + kant && a.bottom <= r.bottom - kant + 0.5,
    fritt: a.left >= b.right - 0.5 || a.top >= b.bottom - 0.5 || b.top >= a.bottom - 0.5,
    klemt: e.scrollHeight > e.clientHeight + 2 && getComputedStyle(e).overflow === 'hidden',
    kuttet: e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflow === 'hidden'});
}
ferdig({ruter: ut});
"""


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("bredde", [1280, 761, 390, 320])
@pytest.mark.parametrize("adresse", [SISTE, PERIODE, ANNEN_DAG])
def test_styrken_er_inne_i_ruta_i_nettleseren(klient, tmp_path, adresse, bredde):
    """T1–T3 målt i Edge eller Chrome. Ville feilet hvis styrken gikk ut over
    ruta eller lå oppå endringen, eller hvis endringen ble kuttet av den."""
    r = _kjoer(_html(klient, adresse), tmp_path, bredde, MAAL)["ruter"]
    assert len(r) > 5, r
    galt = [x for x in r if not x["inne"] or not x["fritt"] or x["klemt"] or (x["ved"] and x["kuttet"])]
    assert galt == [], galt
    if adresse == SISTE and bredde == 1280:
        assert "SGNT" in {x["symbol"] for x in r}, r


GRENSER = r"""
const li = document.querySelector('.kart li'), ut = [];
for (const t of TILFELLER) {
  const a = document.createElement('a');
  a.className = `rute trinn-${t.trinn} nivaa-bredest-${t.nivaa} styrke-bredest` + (t.plass === 'ved' ? ' ved-bredest' : '')
    + (t.ramme ? ` ramme-${t.ramme}` : '');
  a.style.cssText = `inset:auto;left:0;top:0;width:${t.b}px;height:${t.h}px`;
  a.innerHTML = `<span class="ticker">SGNT</span><span class="endring">${t.endring}</span><span class="styrke ${t.klasse}">${t.styrke}</span>`;
  li.append(a);
  const r = a.getBoundingClientRect(), s = a.children[2].getBoundingClientRect(), e = a.children[1].getBoundingClientRect();
  const kant = parseFloat(getComputedStyle(a).borderLeftWidth) + (t.ramme ? 2 : 0);
  ut.push({...t, kant,
    inne: s.width > 1 && s.left >= r.left + kant && s.right <= r.right - kant + 0.5 && s.bottom <= r.bottom - kant + 0.5,
    fritt: s.left >= e.right - 0.5 || s.top >= e.bottom - 0.5});
  a.remove();
}
ferdig({ruter: ut});
"""


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
def test_styrken_faar_plass_i_den_minste_ruta_som_godtas(klient, tmp_path):
    """Gjennomgangen 29.12 (T1): demoen har ikke alle kombinasjonene, så hver
    styrke måles i den minste ruta styrkeplass godtar, under og ved siden av
    endringen. Ville feilet hvis plassen var regnet for liten for ringen,
    rammen, «ikke vurdert» eller en lang endring."""
    from boersometer import _tekstene, styrkeplass, tekstnivaa

    tilfeller = []
    for styrke in (0, 1, 2, 3, None):
        for endring in (1.23, -12.34, 100.25):
            rute = _rute(styrke, endring=endring)
            tekst, styrketekst, ring = _tekstene(rute)
            klasse = ("pille to-av-tre" if styrke == 2 else "pille tre-av-tre") if ring else ""
            minste = {}
            for b in range(50, 260):
                for h in range(40, 106):
                    plass, nivaa = styrkeplass(rute, b, h), tekstnivaa(b, h, "SGNT")
                    if plass and nivaa < 3:
                        minste.setdefault((plass, nivaa), (b, h))
            tilfeller += [
                {"plass": p, "nivaa": n, "b": b, "h": h, "endring": tekst, "styrke": styrketekst, "klasse": klasse}
                | {"ramme": rute.ramme or "", "trinn": rute.fargetrinn}
                for (p, n), (b, h) in minste.items()
            ]
    assert {(t["plass"], bool(t["ramme"])) for t in tilfeller} == {
        (p, r) for p in ("under", "ved") for r in (True, False)
    }
    skript = f"const TILFELLER = {json.dumps(tilfeller)};\n{GRENSER}"
    ruter = _kjoer(_html(klient, SISTE), tmp_path, 1280, skript)["ruter"]
    assert len(ruter) == len(tilfeller)
    galt = [r for r in ruter if not r["inne"] or not r["fritt"]]
    assert galt == [], galt


# --- E2: «ikke vurdert» følger samme regel ------------------------------------


def test_ikke_vurdert_foelger_samme_regel():
    """E2. Ville feilet hvis «ikke vurdert» fortsatt hadde grensen 104 × 69,
    regnet for den gule rammen, eller aldri sto ved siden av endringen."""
    from boersometer import UNDER, VED, styrkelinje, styrkeplass

    uten = _rute(None)
    assert uten.uten_styrke == "ikke vurdert"
    assert styrkeplass(uten, 100, 65) == UNDER and styrkelinje(uten, 100, 65)
    assert styrkeplass(uten, 176, 50) == VED and styrkelinje(uten, 176, 50)
    # Teksten er lengre enn «1 av 3», så ruta må være bredere.
    assert styrkeplass(uten, 90, 120) is None and not styrkelinje(uten, 90, 120)
    assert styrkeplass(uten, 130, 50) is None and styrkeplass(_rute(1), 130, 50) == VED


def test_vrds_viser_ikke_vurdert_i_det_smale_kartet(klient):
    """E2. Ville feilet hvis VRDS, som er lav og bred i kartet på 712 px,
    manglet «ikke vurdert», så ruta så ut som en rute uten plass."""
    klasser = _klassene(_html(klient, SISTE), "VRDS")
    assert "nivaa-bred-1" in klasser, klasser
    assert "styrke-bred" in klasser and "ved-bred" in klasser, klasser


def test_fotnoten_staar_ogsaa_naar_ikke_vurdert_staar_paa_nivaa_1():
    """E2. Fotnoten om en annen grunn står for øyet der en rute viser «ikke
    vurdert». Ville feilet hvis en rute på nivå 1 med teksten ikke telte."""
    from dataclasses import replace

    from boersometer import SMAL, annen_grunn_i_kartet, bygg_boersometer, kart

    rute = replace(_rute(None), tekst="for kort historikk")
    assert rute.annen_grunn
    kartet = kart(bygg_boersometer([rute]), (SMAL,))
    felt = kartet.felt[0]
    liten = replace(felt.ruter[0], nivaa={"smal": 1, "smalest": 1}, styrke=frozenset({"smal"}))
    kartet = replace(kartet, felt=(replace(felt, ruter=(liten,)),))
    assert annen_grunn_i_kartet(kartet) == {"smal"}


# --- E6: setningene i docs/hjelp.md -------------------------------------------


@pytest.mark.parametrize(
    "setning",
    [
        "Mindre ruter har tickeren og endringen i liten skrift, og styrken under endringen eller ved siden av den, "
        "der den får plass, og holder du musa over en rute, står tickeren",
        "Rammen er tykk med en hvit linje innenfor og viser signalet siste børsdag: gul ved 3 av 3 og mørk ved "
        "2 av 3. Velger du en annen dag, står bare den gule.",
        "Forklaringen «Rammen» sier det samme, og at ringen rundt styrken gjelder siste børsdag.",
    ],
)
def test_hjelpen_har_de_godkjente_setningene(setning):
    """T13 og regel 19. Ville feilet hvis docs/hjelp.md ikke fulgte appen etter
    E1, E2, E4 og E5."""
    assert HJELPEN.count(setning) == 1


def test_hjelpen_sier_ikke_lenger_det_gamle_om_rammen():
    """T13. Ville feilet hvis hjelpen fortsatt sa «også når du velger en annen
    dag» om rammen uten å si at bare den gule står."""
    assert "også når du velger en annen dag" not in HJELPEN
    assert "holder du musa over en rute, står tickeren, endringen og styrken i en lapp" in HJELPEN
