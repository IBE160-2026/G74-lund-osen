"""Story 8.44: omvisningen målt i nettleseren (AK24, AK25, AK38–AK41, AK43).

Som test_omvisningen_8_37c_nettleser.py: siden lages av Flasks testklient mot
demobasen, eller en testbase uten demomerket (den ekte versjonen), i
tmp_path (regel 22), og åpnes fra fila i Edge eller Chrome uten hode, uten
server og uten noe fra nettet (AD-8). Omvisningen vises på hvert steg på
siden etter tur, som en side fra hurtigbufferen (pageshow), og hvert steg
måles. Finnes ingen nettleser, hoppes testene over lokalt; i CI feiler de.

Målingene her er regnet fra stegets velgere og fra siden, ikke fra koden
som tegner ringene og boksen.
"""

import json

import pytest

import omvisning
from test_omvisningen_8_37c import dataene, demomal, ekte, ektemal, klient  # noqa: F401
from test_omvisningen_8_37c_nettleser import _foer, _kjoer, pytestmark  # noqa: F401

BREDDENE = [390, 1280, 1920]
HOEYDENE = {390: 844, 1280: 800, 1366: 768, 1920: 1080}
# Så mye to mål kan skille seg og fortsatt være like (avrunding i px).
SLINGRE = 1.0
# Sidene omvisningen går gjennom, og adressen hver har i appen.
SIDENE = ["oversikt", "sortert", "aksje", "investorside", "boersometer", "min_liste", "folg", "innstillinger"]


def _adresse(side: str, aksjen: str) -> str:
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


def _stegene_her(html: str, side: str, adresse: str) -> list[int]:
    """Indeksene til stegene som vises på siden med adressen."""
    stegside = "oversikt" if side == "sortert" else side
    ut = []
    for i, s in enumerate(dataene(html)["steg"]):
        if s["side"] != stegside or not s["html"]:
            continue
        if s["adresse"] and s["adresse"] != adresse:
            continue
        if not s["adresse"] and side == "sortert":
            continue
        ut.append(i)
    return ut


# Hjelperne målingen bygger på. R gir [top, bottom, left, right].
HJELP = r"""
const R = (el) => { const x = el.getBoundingClientRect(); return [x.top, x.bottom, x.left, x.right]; };
const synligEl = (el) => el.getClientRects().length > 0 &&
  el.checkVisibility({opacityProperty: true, visibilityProperty: true});
// Linjene i en tekst: teksten utenfor kopiene fra siden, gruppert etter
// hvor linja står.
const linjer = (el) => {
  const topper = [];
  const gaa = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
  for (let n = gaa.nextNode(); n; n = gaa.nextNode()) {
    if (!n.data.trim() || n.parentElement.closest(".omvisning-klon, .skjult")) continue;
    const r = document.createRange();
    r.selectNodeContents(n);
    for (const k of r.getClientRects()) {
      const midt = (k.top + k.bottom) / 2;
      if (k.width > 1 && k.height > 1 && !topper.some((y) => Math.abs(y - midt) < 6)) topper.push(midt);
    }
  }
  return topper.length;
};
// Gjennomgangen 13.12 (TH11): vent til boksen står og boksen, ringene og
// rullingen er de samme tre målinger på rad, i stedet for en fast tid. Høyst
// to sekunder, så et steg uten boks feiler som før.
const rolig = async (maks = 2000) => {
  const bilde = () => JSON.stringify([
    window.scrollY,
    ...Array.from(document.querySelectorAll(".omvisning, .omvisning-ring")).map(R),
  ]);
  // Bare setTimeout (vent): med --virtual-time-budget og --dump-dom kommer
  // requestAnimationFrame ikke alltid, og skriptet ble stående (kjøringen
  // 14.12 kl. 01:16–01:19).
  await vent(20);
  const slutt = performance.now() + maks;
  let forrige = null;
  let like = 0;
  while (performance.now() < slutt) {
    const naa = document.querySelector(".omvisning") ? bilde() : null;
    like = naa !== null && naa === forrige ? like + 1 : 0;
    if (like >= 3) return;
    forrige = naa;
    await vent(20);
  }
};
const visPaaNytt = async (i, adresse) => {
  sessionStorage.setItem("ose-omvisning", JSON.stringify({i, retning: 1, adresse}));
  window.dispatchEvent(new PageTransitionEvent("pageshow", {persisted: true}));
  await rolig();
};
"""

# AK25: ringene mot alt annet synlig på siden. For hver ring: rektangelet og
# det indre uten kanten. Hindringene er tekstene (rektanglene til
# tekstnodene) og det elementene tegner selv: hele elementet for en knapp, et
# felt, et bilde, en SVG eller en bakgrunn som ikke er gjennomsiktig, og
# kantene for seg. Det ringede og det inni er unntatt, og et element rundt
# det ringede som tegner noe (et kort), må ha ringen helt innenfor kanten.
RINGENE = r"""
const ringede = (s) => {
  const symbol = (sessionStorage.getItem("ose-omvisning-aksje") || "").replace("/aksje/", "");
  const finn = (v0) => {
    let v = v0.replace(/^1:/, "");
    if (v.startsWith("strek:")) v = v.slice(6);
    v = v.split("{symbol}").join(symbol);
    let el = [];
    try { el = Array.from(document.querySelectorAll(v)); } catch (e) { el = []; }
    return el.filter((e) => e.getClientRects().length && !e.closest(".omvisning"));
  };
  const ut = [];
  for (const v of [...(s.anker || []), ...(s.ringer || [])]) ut.push(...finn(v));
  // Kolonnene: overskriften og cellene under (steg 7 og 8).
  const kolonne = (th) => {
    const t = th.closest("table");
    if (!t) return [];
    return [th, ...Array.from(t.querySelectorAll("tbody tr")).map((r) => r.cells[th.cellIndex]).filter(Boolean)];
  };
  for (const el of [...ut]) if (el.tagName === "TH" && s.kolonnerader) ut.push(...kolonne(el));
  if (s.kolonne) for (const th of finn(s.kolonne)) ut.push(...kolonne(th));
  // Steg 27: panelet når det er åpent.
  const panelet = document.getElementById("notatpanel");
  if (panelet && !panelet.hidden && s.handling === "panelet") ut.push(panelet);
  // Synes et element ikke i boksen det ruller sidelengs i (G9), ringer steget
  // boksen.
  return ut.map((el) => {
    for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      if (p.scrollWidth > p.clientWidth + 1 && /auto|scroll/.test(getComputedStyle(p).overflowX)) {
        const a = R(el), b = R(p);
        return Math.min(a[3], b[3]) - Math.max(a[2], b[2]) > 0 ? el : p;
      }
    }
    return el;
  });
};
const gjennomsiktig = (c) => !c || c === "transparent" || /rgba\([^)]*,\s*0\)$/.test(c);
const rulleboks = (el) => {
  for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
    if (p.scrollWidth > p.clientWidth + 1 && /auto|scroll/.test(getComputedStyle(p).overflowX)) return R(p);
  }
  return null;
};
const klipp = (r, el) => {
  let [t, b, l, h] = r;
  t = Math.max(t, 0); b = Math.min(b, innerHeight); l = Math.max(l, 0); h = Math.min(h, document.documentElement.clientWidth);
  const box = rulleboks(el);
  if (box) { l = Math.max(l, box[2]); h = Math.min(h, box[3]); }
  return b - t > 0 && h - l > 0 ? [t, b, l, h] : null;
};
const overlapp = (a, b) => Math.min(a[1], b[1]) - Math.max(a[0], b[0]) > 1 && Math.min(a[3], b[3]) - Math.max(a[2], b[2]) > 1;
const inni = (a, b) => a[0] >= b[0] - 1 && a[1] <= b[1] + 1 && a[2] >= b[2] - 1 && a[3] <= b[3] + 1;
const navnet = (el) => el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") +
  (typeof el.className === "string" && el.className ? "." + el.className.trim().split(/\s+/).join(".") : "");
const hindringer = (ringet) => {
  const ut = [];
  const unntatt = (el) => ringet.some((r) => r === el || r.contains(el));
  // Bare det som når inn over en ring, kan krysse den (Min liste med alle
  // aksjene har for mange elementer til å se på alle innen tidsgrensen).
  const ringene = Array.from(document.querySelectorAll(".omvisning-ring")).map(R);
  const naer = (r) => ringene.some((x) => overlapp(x, r));
  for (const el of document.body.querySelectorAll("*")) {
    const r = R(el);
    if (!naer(r)) continue;
    if (el.closest(".omvisning, .omvisning-ring, script, style, template") || !synligEl(el)) continue;
    if (el.closest("svg") && el.tagName.toLowerCase() !== "svg") continue;
    if (unntatt(el)) continue;
    const s = getComputedStyle(el);
    const side = (b, st) => b > 0 && st !== "none";
    const bt = side(parseFloat(s.borderTopWidth), s.borderTopStyle) ? parseFloat(s.borderTopWidth) : 0;
    const bb = side(parseFloat(s.borderBottomWidth), s.borderBottomStyle) ? parseFloat(s.borderBottomWidth) : 0;
    const bl = side(parseFloat(s.borderLeftWidth), s.borderLeftStyle) ? parseFloat(s.borderLeftWidth) : 0;
    const br = side(parseFloat(s.borderRightWidth), s.borderRightStyle) ? parseFloat(s.borderRightWidth) : 0;
    const bakgrunn = !gjennomsiktig(s.backgroundColor) || s.backgroundImage !== "none";
    const fylt = bakgrunn || /^(button|input|select|textarea|img|svg|canvas|video)$/i.test(el.tagName);
    const deler = [];
    if (fylt) deler.push([r, navnet(el)]);
    else {
      if (bt) deler.push([[r[0], r[0] + bt, r[2], r[3]], navnet(el) + " (kant)"]);
      if (bb) deler.push([[r[1] - bb, r[1], r[2], r[3]], navnet(el) + " (kant)"]);
      if (bl) deler.push([[r[0], r[1], r[2], r[2] + bl], navnet(el) + " (kant)"]);
      if (br) deler.push([[r[0], r[1], r[3] - br, r[3]], navnet(el) + " (kant)"]);
    }
    if (!deler.length) continue;
    ut.push({el, r, indre: [r[0] + bt, r[1] - bb, r[2] + bl, r[3] - br], navn: navnet(el),
             deler: deler.map(([d, n]) => [klipp(d, el), n]).filter(([d]) => d)});
  }
  const gaa = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n = gaa.nextNode(); n; n = gaa.nextNode()) {
    const el = n.parentElement;
    if (!n.data.trim() || !el || !naer(R(el))) continue;
    if (el.closest(".omvisning, .omvisning-ring, script, style, title, .skjult") || unntatt(el) || !synligEl(el)) continue;
    const rr = document.createRange();
    rr.selectNodeContents(n);
    for (const k of rr.getClientRects()) {
      const c = klipp([k.top, k.bottom, k.left, k.right], el);
      if (c && k.width > 1 && k.height > 1) ut.push({el: null, deler: [[c, "«" + n.data.trim().slice(0, 30) + "»"]]});
    }
  }
  return ut;
};
// For hver ring: det den ringer (elementene med midten inne i ringen). Et
// element rundt alt ringen ringer, og som tegner noe (et kort), må ha ringen
// helt innenfor kanten. Et element rundt bare noe av det (som thead rundt
// overskriften i en kolonne) er unntatt. Ellers teller det elementet tegner.
const kryssinger = (s) => {
  const ringet = ringede(s);
  const hind = hindringer(ringet);
  const ut = [];
  for (const ring of document.querySelectorAll(".omvisning-ring")) {
    const st = getComputedStyle(ring);
    const r = R(ring);
    const k = parseFloat(st.borderTopWidth);
    const indre = [r[0] + k, r[1] - k, r[2] + k, r[3] - k];
    const egne = ringet.filter((e) => { const x = R(e); const my = (x[0] + x[1]) / 2, mx = (x[2] + x[3]) / 2;
      return my >= r[0] && my <= r[1] && mx >= r[2] && mx <= r[3]; });
    for (const h of hind) {
      if (h.el && egne.length && egne.some((e) => h.el.contains(e))) {
        if (egne.every((e) => h.el.contains(e)) && h.el !== document.body && overlapp(r, h.r) && !inni(r, h.indre) && !inni(h.r, indre)) {
          ut.push([ring.className, h.navn + " (rundt)", r.map(Math.round), h.indre.map(Math.round)]);
        }
        continue;
      }
      for (const [d, navn] of h.deler) {
        if (overlapp(r, d) && !inni(d, indre)) ut.push([ring.className, navn, r.map(Math.round), d.map(Math.round)]);
      }
    }
  }
  return ut;
};
"""

# Hvert steg: radene (AK24), knappene, fotnoten og linjene (AK43), og ringene
# (AK25).
STEGENE = r"""
const ut = [];
for (const i of INDEKSENE) {
  // Det første steget er åpnet fra start (_foer).
  if (i === INDEKSENE[0]) await rolig();
  else await visPaaNytt(i, ADRESSEN);
  const boks = document.querySelector(".omvisning");
  if (!boks) { ut.push({i, feil: "ingen boks"}); continue; }
  const s = JSON.parse(document.getElementById("omvisning").dataset.steg)[i];
  // Et steg som ikke vises for eksempelet, hoppes over av omvisningen, og
  // boksen viser da et annet steg.
  const tittel = boks.querySelector("h2");
  if (!tittel || tittel.textContent.trim() !== s.tittel) { ut.push({i, nr: s.nr, hoppet: true}); continue; }
  const rader = Array.from(boks.querySelectorAll(".omvisning-rad")).filter(synligEl);
  const radene = rader.map((li) => {
    const f = li.querySelector(":scope > .forklaring");
    // Som på main: kolonnen med merket er så bred som merket i raden
    // (grid-template-columns: minmax(0, auto) 1fr), målt på en kopi.
    const kopi = li.cloneNode(true);
    kopi.classList.remove("omvisning-rad-bred");
    kopi.style.cssText = "position: absolute; visibility: hidden; left: 0; top: 0; width: " +
      li.getBoundingClientRect().width + "px; grid-template-columns: minmax(0, auto) 1fr; grid-column: auto;";
    li.parentElement.appendChild(kopi);
    const paaMain = linjer(kopi.querySelector(":scope > .forklaring"));
    kopi.remove();
    return {x: R(f)[2], linjer: linjer(f), paaMain, tekst: f.textContent.trim().slice(0, 40)};
  });
  const merker = Array.from(boks.querySelectorAll(".omvisning-rad .merket :is(.pille, .retningspille, .brikke)"))
    .filter((m) => synligEl(m) && !m.closest(".omvisning-klon")).map((m) => [m.className, R(m)[1] - R(m)[0]]);
  const kn = (v) => { const b = boks.querySelector(v); return b && !b.hidden ? R(b) : null; };
  const graa = Array.from(boks.querySelectorAll(".omvisning-innhold > .omvisning-graa")).filter(synligEl)
    .filter((p) => !(p.previousElementSibling && p.previousElementSibling.matches(".omvisning-graa") && synligEl(p.previousElementSibling)))
    .map((p) => parseFloat(getComputedStyle(p).borderTopWidth));
  const kopiene = Array.from(boks.querySelectorAll("ul.omvisning-klon a.visknapp")).map(R);
  const sidens = Array.from(document.querySelectorAll("nav.visvalg a.visknapp")).filter((a) => !a.closest(".omvisning")).map(R);
  ut.push({
    i, nr: s.nr, boks: R(boks), oeverst: s.boks === "oeverst", radene, merker, graa, kopiene, sidens,
    knapper: {lukk: kn(".omvisning-lukk"), tilbake: kn(".omvisning-tilbake"), neste: kn(".omvisning-neste")},
    kryss: kryssinger(s),
  });
}
ferdig({ut});
"""

# Gjennomgangen 13.12 (TH11): nøkkelen er versjonen, siden og bredden, og
# basen er den samme malen i alle testene her (demomal og ektemal), så et treff
# er det samme som en ny måling. En test som endrer basen, kan ikke bruke
# _maal.
_MAALT: dict = {}


def _maal(versjon_klient, tmp_path, versjon: str, side: str, bredde: int) -> list[dict] | None:
    """Målingene for stegene på siden, regnet én gang per versjon, side og
    bredde (testene under leser de samme)."""
    noekkel = (versjon, side, bredde)
    if noekkel in _MAALT:
        return _MAALT[noekkel]
    oversikten = versjon_klient.get("/").data.decode("utf-8")
    aksjen = dataene(oversikten)["aksjen"]
    adresse = _adresse(side, aksjen)
    svar = versjon_klient.get(adresse)
    if svar.status_code != 200:
        _MAALT[noekkel] = None
        return None
    html = svar.data.decode("utf-8")
    indeksene = _stegene_her(html, side, adresse)
    if not indeksene:
        _MAALT[noekkel] = None
        return None
    # Tre steg om gangen, så hver kjøring i Edge holder seg godt under
    # tidsgrensen i _kjoer (30 s). Steg 27 åpner notatpanelet fra 1056 px, og
    # panelskriptet laster da siden på nytt, så det steget måles alene, åpnet
    # fra start (som i test_omvisningen_8_37c_nettleser).
    stegene = dataene(html)["steg"]
    delene: list[list[int]] = []
    for i in indeksene:
        if (
            stegene[i].get("handling") == "panelet"
            or not delene
            or len(delene[-1]) == 3
            or (stegene[delene[-1][0]].get("handling") == "panelet")
        ):
            delene.append([i])
        else:
            delene[-1].append(i)
    ut = []
    for del_ in delene:
        # En feil i skriptet kommer tilbake som feil, ikke som en side uten svar.
        skript = (
            HJELP
            + RINGENE
            + "try {"
            + STEGENE.replace("INDEKSENE", json.dumps(del_)).replace("ADRESSEN", json.dumps(adresse))
            + "} catch (e) { ferdig({ut: [{feil: String((e && e.stack) || e)}]}); }"
        )
        ut += _kjoer(html, tmp_path, bredde, HOEYDENE[bredde], skript, _foer(adresse, del_[0], aksjen))["ut"]
    ut = [s for s in ut if not s.get("hoppet")]
    _MAALT[noekkel] = ut
    return ut


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.param, request.getfixturevalue("klient" if request.param == "demo" else "ekte")


# Gjennomgangen 13.12 (TH8): sidene som ikke har steg i en versjon. Alle andre
# skal ha steg, så en side som mister stegene sine, feiler i stedet for å
# hoppes over. Investorsiden finnes bare i demoen (ruta svarer 404 i den ekte
# versjonen, app.demoselskap).
UTEN_STEG = {("ekte", "investorside")}


def _stegene(versjon, tmp_path, side, bredde):
    navn, k = versjon
    ut = _maal(k, tmp_path, navn, side, bredde)
    if (navn, side) in UTEN_STEG:
        assert ut is None, f"{side} har steg i {navn}, så UTEN_STEG er feil"
        pytest.skip(f"{side} har ingen steg i {navn} (UTEN_STEG)")
    assert ut, f"{side} har ingen steg i {navn}"
    assert all("feil" not in s for s in ut), ut
    return ut


# --- AK24 -------------------------------------------------------------------


@pytest.mark.parametrize("bredde", BREDDENE)
@pytest.mark.parametrize("side", SIDENE)
def test_ak24_forklaringene_starter_paa_samme_x(versjon, tmp_path, side, bredde):
    """Ville feilet hvis en forklaring i et steg startet lenger til høyre enn
    de andre, fordi kolonnen med merket var så bred som merket i hver rad for
    seg (funnene 11.12 kl. 19:00, AK24)."""
    feil = []
    for s in _stegene(versjon, tmp_path, side, bredde):
        xer = [r["x"] for r in s["radene"]]
        if len(xer) > 1 and max(xer) - min(xer) > SLINGRE:
            feil.append((s["nr"], [(round(r["x"], 1), r["tekst"]) for r in s["radene"]]))
    assert feil == []


@pytest.mark.parametrize("bredde", BREDDENE)
@pytest.mark.parametrize("side", SIDENE)
def test_ak24_merkene_er_18_px(versjon, tmp_path, side, bredde):
    """Ville feilet hvis merkene i radene var høyere enn merkene i boksene
    «Slik leser du …» etter 8.42 (18 px, svaret 11.12 kl. 20:20 på spørsmål
    18), som retningspillen på 24 px."""
    feil = []
    for s in _stegene(versjon, tmp_path, side, bredde):
        for klasse, h in s["merker"]:
            if abs(h - 18) > 0.6:
                feil.append((s["nr"], klasse, round(h, 2)))
    assert feil == []


@pytest.mark.parametrize("bredde", BREDDENE)
@pytest.mark.parametrize("side", ["oversikt", "min_liste"])
def test_ak24_alle_og_min_liste_ikke_stoerre_enn_paa_siden(versjon, tmp_path, side, bredde):
    """Ville feilet hvis kopien av «Alle» eller «Min liste» i steg 5 eller 26
    var høyere eller bredere enn knappen på siden (AK24)."""
    stegene = [s for s in _stegene(versjon, tmp_path, side, bredde) if s["nr"] in (5, 26)]
    assert stegene, "steg 5 eller 26 mangler"
    for s in stegene:
        assert len(s["kopiene"]) == 2 and len(s["sidens"]) == 2, s
        for kopi, siden in zip(s["kopiene"], s["sidens"], strict=True):
            assert kopi[1] - kopi[0] <= siden[1] - siden[0] + SLINGRE, (s["nr"], "høyere", kopi, siden)
            assert kopi[3] - kopi[2] <= siden[3] - siden[2] + SLINGRE, (s["nr"], "bredere", kopi, siden)


# --- AK43 -------------------------------------------------------------------

FEM_STEG = {18, 19, 20, 28, 29}


@pytest.mark.parametrize("bredde", [1280, 1920])
def test_ak43_knappene_paa_samme_sted_i_alle_steg(versjon, tmp_path, bredde):
    """Ville feilet hvis «Lukk», «Tilbake» eller «Neste» sto et annet sted i
    ett steg enn i de andre, som «Lukk» i den smalere boksen i steg 18 før
    8.44 (AK43 c). Gjennomgangen 13.12 (TH8): alle stegene er med, også et
    steg med boksen øverst (etter AK38 har ingen steg det), og en side uten
    steg feiler, utenom UTEN_STEG."""
    plassene = {"lukk": set(), "tilbake": set(), "neste": set()}
    for side in SIDENE:
        navn, _ = versjon
        if (navn, side) in UTEN_STEG:
            continue
        for s in _stegene(versjon, tmp_path, side, bredde):
            for knapp, r in s["knapper"].items():
                if r is None:
                    continue
                # Fra høyre og nederste kant i vinduet, så siden ikke teller med.
                b = HOEYDENE[bredde]
                plassene[knapp].add((s["nr"], round(bredde - r[2]), round(bredde - r[3]), round(b - r[1])))
    for knapp, steg in plassene.items():
        assert steg, knapp
        ulike = {(v, h, n) for _, v, h, n in steg}
        assert len(ulike) == 1, (knapp, sorted(steg))


@pytest.mark.parametrize("bredde", BREDDENE)
@pytest.mark.parametrize("side", SIDENE)
def test_ak43_strek_over_fotnoten(versjon, tmp_path, side, bredde):
    """Ville feilet hvis en grå fotnote sto uten en tynn strek over (AK43 b)."""
    feil = []
    for s in _stegene(versjon, tmp_path, side, bredde):
        for bredden in s["graa"]:
            if not 0.5 <= bredden <= 1.5:
                feil.append((s["nr"], bredden))
    assert feil == []


@pytest.mark.parametrize("bredde", [1280, 1920])
@pytest.mark.parametrize("side", ["aksje", "investorside", "folg"])
def test_ak43_radene_brytes_ikke_mer_enn_paa_main(versjon, tmp_path, side, bredde):
    """Ville feilet hvis en rad i steg 18, 19, 20, 28 eller 29 fikk flere
    linjer med den faste kolonnen enn med kolonnen fra main, der den var så
    bred som merket i raden (AK43)."""
    feil = []
    sett = set()
    for s in _stegene(versjon, tmp_path, side, bredde):
        if s["nr"] not in FEM_STEG:
            continue
        sett.add(s["nr"])
        for r in s["radene"]:
            if r["linjer"] > r["paaMain"]:
                feil.append((s["nr"], r["tekst"], r["linjer"], r["paaMain"]))
    assert sett, "ingen av de fem stegene på siden"
    assert feil == []


@pytest.mark.parametrize("bredde", [1280, 1920])
def test_ak43_steg_19_har_lenken_i_kolonnen(versjon, tmp_path, bredde):
    """Ville feilet hvis lenken til investorsiden i steg 19 sto i linja med
    teksten i stedet for i kolonnen til venstre (AK43 a)."""
    s = next((s for s in _stegene(versjon, tmp_path, "aksje", bredde) if s["nr"] == 19), None)
    if s is None:
        pytest.skip("steg 19 vises ikke for eksempelet")
    assert len(s["radene"]) == 1 and s["radene"][0]["tekst"].startswith("selskapets egne sider"), s["radene"]


# --- AK25 -------------------------------------------------------------------

# Unntakene: (steg, det ringen krysser) -> (sidene og breddene, grunnen). Alle
# er tilfeller der det ringede står helt inntil kanten på cellen, kortet eller
# vinduet, så ringen (3 px kant) ikke kan ha det inne uten å gå over kanten
# (spørsmål 19: «går det ikke»). Testen feiler hvis et unntak ikke trengs
# lenger på en side og bredde det står for.
UNNTAK: dict = {
    (6, "button.stjerneknapp.merket"): (
        {("oversikt", 390)},
        "★ står øverst i cellen med navnet, inntil kanten, og ringes med navnet",
    ),
    (7, "th"): (
        {("oversikt", 1280), ("oversikt", 1920)},
        "overskriften over gruppen går over alle kolonnene, så ringen om to kolonner krysser den",
    ),
    (26, "«3 av 3 ·»"): ({("min_liste", 390)}, "linja under ★ står nederst i kortet ved 390 px"),
    (26, "«↔ Blandet»"): ({("min_liste", 390)}, "linja under ★ står nederst i kortet ved 390 px"),
    (29, "th.valg"): ({("folg", 390)}, "tabellen går helt ut til kanten av vinduet ved 390 px"),
}


@pytest.mark.parametrize("bredde", BREDDENE)
@pytest.mark.parametrize("side", SIDENE)
def test_ak25_ingen_ring_krysser_noe(klient, tmp_path, side, bredde):  # noqa: F811
    """Ville feilet hvis en ring krysset eller dekket et annet element enn det
    steget ringer: ringen rundt «Selskap» over «★ = Min liste» i steg 8,
    ringen rundt periodeknappene over kanten på «Hovedindeksen» i steg 10,
    eller en annen ring over en tekst eller et kort (funnene 11.12 kl. 19:02
    og 19:04, AK25). Stegene er alle med anker, ringer eller kolonne, funnet
    av dataene."""
    # Gjennomgangen 13.12 (TH8): en side uten steg feiler.
    ut = _stegene(("demo", klient), tmp_path, side, bredde)
    feil = []
    brukt = set()
    for s in ut:
        for k in s["kryss"]:
            noekkel = (s["nr"], k[1])
            if noekkel in UNNTAK and (side, bredde) in UNNTAK[noekkel][0]:
                brukt.add(noekkel)
                continue
            feil.append((s["nr"], *k))
    assert feil == [], "\n".join(map(str, feil))
    ubrukte = {u for u, (her, _) in UNNTAK.items() if (side, bredde) in her} - brukt
    assert not ubrukte, f"Unntak som ikke trengs lenger: {ubrukte}"


# --- AK38: boksen nede til høyre i steg 15 og 16 (ønsket 12.12 kl. 18:21) --------

GRAFEN = r"""
await visPaaNytt(INDEKSEN, ADRESSEN);
const boks = document.querySelector(".omvisning");
const graf = document.querySelector("main figure svg.graf");
const linja = document.querySelector("main figure svg.graf polyline.kurslinje");
const merkene = Array.from(document.querySelectorAll("main figure svg.graf .signaldag")).filter(synligEl).map(R);
const rader = Array.from(boks.querySelectorAll(".omvisning-rad, .omvisning-innhold > p")).filter(synligEl)
  .map((el) => ({tekst: el.textContent.trim().slice(0, 50), linjer: linjer(el.querySelector(":scope > .forklaring") || el)}));
ferdig({boks: R(boks), graf: graf ? R(graf) : null, linja: linja ? R(linja) : null, merkene, rader, hoeyde: innerHeight});
"""


def _ett_steg(k, tmp_path, adresse, nr, bredde, hoeyde, skript, aksjen=None):
    html = k.get(adresse).data.decode("utf-8")
    d = dataene(html)
    i = next(j for j, s in enumerate(d["steg"]) if s["nr"] == nr)
    aksjen = aksjen or dataene(k.get("/").data.decode("utf-8"))["aksjen"]
    skript = HJELP + skript.replace("INDEKSEN", str(i)).replace("ADRESSEN", json.dumps(adresse))
    return _kjoer(html, tmp_path, bredde, hoeyde, skript, _foer(adresse, i, aksjen))


def _hoeyre_nede(boks, bredde, hoeyde) -> bool:
    """Boksen står nede til høyre, 16 px fra kantene, som i de andre stegene."""
    return abs(bredde - 16 - boks[3]) <= SLINGRE and abs(hoeyde - 16 - boks[1]) <= SLINGRE


@pytest.mark.parametrize("bredde", [390, 1280, 1366, 1920])
@pytest.mark.parametrize("nr", [15, 16])
def test_ak38_boksen_nede_til_hoeyre_under_kurslinja(versjon, tmp_path, nr, bredde):
    """Ville feilet hvis boksen i steg 15 eller 16 sto øverst ved 1280, 1366
    eller 1920 px, ikke nede til høyre som i de andre stegene, var bredere enn
    ca. 420 px, dekket kurslinja eller et merke på den, eller hadde en linje
    som brytes; eller ikke sto øverst ved 390 px (AK38, gruppens ønske 12.12
    kl. 18:21). Volumet og navnene til høyre er ikke med."""
    _, k = versjon
    aksjen = dataene(k.get("/").data.decode("utf-8"))["aksjen"]
    hoeyde = HOEYDENE[bredde]
    r = _ett_steg(k, tmp_path, aksjen, nr, bredde, hoeyde, GRAFEN)
    boks, linja = r["boks"], r["linja"]
    assert r["graf"] and linja, r
    if bredde == 390:
        assert abs(boks[0]) <= SLINGRE, ("boksen står ikke øverst", boks)
        return
    assert boks[3] - boks[2] <= 425, ("boksen er for bred", boks)
    assert _hoeyre_nede(boks, bredde, hoeyde), ("boksen står ikke nede til høyre", boks)
    assert linja[0] >= -SLINGRE and linja[1] <= hoeyde + SLINGRE, ("kurslinja er ikke i vinduet", linja, hoeyde)

    def dekker(x):
        return boks[2] < x[3] - SLINGRE and boks[3] > x[2] + SLINGRE and boks[0] < x[1] - SLINGRE and boks[1] > x[0]

    assert not dekker(linja), ("boksen dekker kurslinja", boks, linja)
    assert [m for m in r["merkene"] if dekker(m)] == [], ("boksen dekker merker på kurslinja", boks)
    brutt = [x for x in r["rader"] if x["linjer"] > 1]
    assert brutt == [], brutt


@pytest.mark.parametrize("bredde", [1280, 1920])
def test_ak38_knappene_som_i_steg_14_og_17(versjon, tmp_path, bredde):
    """Ville feilet hvis «Lukk», «Tilbake» eller «Neste» i steg 15 eller 16
    sto et annet sted enn i steg 14 og 17, så gruppen måtte flytte musa for å
    gå videre (AK38, ønsket 12.12 kl. 18:21)."""
    stegene = {s["nr"]: s for s in _stegene(versjon, tmp_path, "aksje", bredde)}
    assert {14, 15, 16, 17} <= set(stegene), sorted(stegene)
    for navn in ("lukk", "tilbake", "neste"):
        punkt = {nr: stegene[nr]["knapper"][navn] for nr in (14, 15, 16, 17)}
        assert all(p for p in punkt.values()), (navn, punkt)
        hoeyre = {nr: round(p[3]) for nr, p in punkt.items()}
        bunn = {nr: round(p[1]) for nr, p in punkt.items()}
        assert max(hoeyre.values()) - min(hoeyre.values()) <= SLINGRE, (navn, hoeyre)
        assert max(bunn.values()) - min(bunn.values()) <= SLINGRE, (navn, bunn)


# --- AK39: steg 10 som tre rader -----------------------------------------------

STEG_10 = r"""
await visPaaNytt(INDEKSEN, ADRESSEN);
const boks = document.querySelector(".omvisning");
const innhold = boks.querySelector(".omvisning-innhold");
const rader = Array.from(boks.querySelectorAll(".omvisning-rad")).filter(synligEl)
  .map((li) => li.querySelector(".forklaring").textContent.trim());
const kontroller = Array.from(innhold.querySelectorAll("a, button, input:not([type=hidden]), .pil")).filter(synligEl).map(R);
const dato = innhold.querySelector("li.datoen");
const linja = dato ? Array.from(dato.querySelectorAll(".pil, input[type=date]")).filter(synligEl).map(R) : [];
ferdig({boks: R(boks), innhold: R(innhold), sw: innhold.scrollWidth, cw: innhold.clientWidth,
        kort: innhold.querySelectorAll(".omvisning-kort").length, rader, kontroller, linja,
        hoeyde: innerHeight, bredde: document.documentElement.clientWidth});
"""


@pytest.mark.parametrize("bredde", BREDDENE)
def test_ak39_steg_10_tre_rader_uten_rullefelt(versjon, tmp_path, bredde):
    """Ville feilet med de tre kortene fra før: den tredje kolonnen var
    kuttet, knappene sto under hverandre, boksen var 460 px og fikk et
    vannrett rullefelt (beskjeden kl. 14:02, AK39)."""
    _, k = versjon
    hoeyde = HOEYDENE[bredde]
    r = _ett_steg(k, tmp_path, "/", 10, bredde, hoeyde, STEG_10)
    boks, innhold = r["boks"], r["innhold"]
    assert r["kort"] == 0, r
    assert r["rader"] == ["Siste børsdag", "Endringen over en periode", "Bla, eller velg en dag"], r["rader"]
    assert r["sw"] <= r["cw"] + 1, ("vannrett rullefelt", r["sw"], r["cw"])
    for k_ in r["kontroller"]:
        assert k_[2] >= innhold[2] - SLINGRE and k_[3] <= innhold[3] + SLINGRE, ("kuttet", k_, innhold)
    assert len(r["linja"]) == 3, r["linja"]
    assert max(x[0] for x in r["linja"]) - min(x[0] for x in r["linja"]) <= 2, ("‹ dato › på flere linjer", r["linja"])
    if bredde == 390:
        assert abs(boks[2]) <= SLINGRE and abs(boks[3] - bredde) <= SLINGRE and abs(boks[1] - hoeyde) <= SLINGRE, boks
    else:
        assert boks[3] - boks[2] <= 425, ("boksen er for bred", boks)
        assert _hoeyre_nede(boks, bredde, hoeyde), ("boksen er flyttet", boks)


# --- AK40: investorsiden i steg 20 -----------------------------------------------

STEG_20 = r"""
await visPaaNytt(INDEKSEN, ADRESSEN);
const boks = document.querySelector(".omvisning");
const b = R(boks);
const deler = {};
for (const v of ["p.boble", "figcaption.ki-merke", "p.oppdiktet"]) { const e = document.querySelector(v); deler[v] = e ? R(e) : null; }
const dekket = [];
const gaa = document.createTreeWalker(document.querySelector("main"), NodeFilter.SHOW_TEXT);
for (let n = gaa.nextNode(); n; n = gaa.nextNode()) {
  if (!n.data.trim() || n.parentElement.closest(".skjult") || !synligEl(n.parentElement)) continue;
  const rr = document.createRange();
  rr.selectNodeContents(n);
  for (const k of rr.getClientRects()) {
    if (k.width > 1 && k.height > 1 && k.left < b[3] - 1 && k.right > b[2] + 1 && k.top < b[1] - 1 && k.bottom > b[0] + 1)
      dekket.push(n.data.trim().slice(0, 30));
  }
}
ferdig({boks: b, deler, dekket, hoeyde: innerHeight, bredde: document.documentElement.clientWidth});
"""


def _demosymbolene() -> list[str]:
    import demo

    alle = [a.symbol for a in demo.DEMOUNIVERS]
    alle += [a.symbol for a in getattr(demo, "EGNE_I_DEMOEN", ())]
    alle += [a[0] if isinstance(a, tuple) else a.symbol for a in getattr(demo, "DEMOBOERSEN", ())]
    return list(dict.fromkeys(alle))


@pytest.mark.parametrize("bredde", BREDDENE)
@pytest.mark.parametrize("symbol", _demosymbolene())
def test_ak40_teksten_under_slagordet_er_synlig(klient, tmp_path, symbol, bredde):  # noqa: F811
    """Ville feilet hvis steg 20 lot slagordet, «Illustrasjon laget av KI» eller
    «Oppdiktet selskap i demoen …» stå under boksen eller utenfor vinduet,
    eller en linje i teksten gikk inn under boksen (beskjeden kl. 14:10–14:12,
    AK40). Gjelder investorsidene i demoen som har tegning."""
    adresse = f"/investorside/{symbol}"
    svar = klient.get(adresse)
    side = svar.data.decode("utf-8")
    if (
        svar.status_code != 200
        or '<figure class="tegningen">' not in side
        or "<img" not in side.split('<figure class="tegningen">')[1][:400]
    ):
        pytest.skip(f"{symbol} har ingen investorside med tegning")
    hoeyde = HOEYDENE[bredde]
    r = _ett_steg(klient, tmp_path, adresse, 20, bredde, hoeyde, STEG_20, aksjen=f"/aksje/{symbol}")
    boks = r["boks"]
    if bredde == 390:
        assert abs(boks[1] - hoeyde) <= SLINGRE and abs(boks[2]) <= SLINGRE, ("boksen er flyttet", boks)
    else:
        assert _hoeyre_nede(boks, bredde, hoeyde), ("boksen er flyttet", boks)
    for v, d in r["deler"].items():
        assert d, (v, "mangler")
        assert d[0] >= -SLINGRE and d[1] <= hoeyde + SLINGRE, (v, "utenfor vinduet", d, hoeyde)
        under = (
            boks[2] < d[3] - SLINGRE
            and boks[3] > d[2] + SLINGRE
            and boks[0] < d[1] - SLINGRE
            and boks[1] > d[0] + SLINGRE
        )
        assert not under, (v, "under boksen", d, boks)
    assert r["dekket"] == [], r["dekket"]


# --- AK41: ringen i steg 9 tar med Min liste --------------------------------------

STEG_9 = r"""
await visPaaNytt(INDEKSEN, ADRESSEN);
const el = (v) => { const e = document.querySelector(v); return e ? R(e) : null; };
ferdig({store: Array.from(document.querySelectorAll(".omvisning-ring.stor")).map(R),
        ml: el("#boersdagen-kort-fortalt .min-liste-linje"), oppsett: el("#boersdagen-kort-fortalt .ki-oppsett"),
        boks: R(document.querySelector(".omvisning"))});
"""


@pytest.mark.parametrize(("bredde", "hoeyde"), [(1366, 768), (1920, 1080)])
def test_ak41_ringen_i_steg_9_tar_med_min_liste(versjon, tmp_path, bredde, hoeyde):
    """Ville feilet hvis ringen i steg 9 bare tok KI-oppsettet, ikke linja om
    Min liste med radene og «Skrevet av appen.» (beskjeden kl. 16:18, AK41).
    Som ECH12: ringen går under boksen bare når den er høyere enn plassen
    over boksen."""
    navn, k = versjon
    html = k.get("/").data.decode("utf-8")
    # Klassene, ikke ordene: ankrene til steg 9 har «min-liste-linje» og
    # «ki-oppsett» i velgerne, så ordene står alltid i siden.
    if navn == "demo":
        assert 'class="min-liste-linje"' in html, "demoen har ingen linje om Min liste"
    if 'class="min-liste-linje"' not in html or 'class="ki-oppsett"' not in html:
        pytest.skip("ingen linje om Min liste med oppsettet")
    r = _ett_steg(k, tmp_path, "/", 9, bredde, hoeyde, STEG_9)
    assert len(r["store"]) == 1, r
    ring = r["store"][0]

    def inni(a, b):
        return a[0] >= b[0] - 0.5 and a[1] <= b[1] + 0.5 and a[2] >= b[2] - 0.5 and a[3] <= b[3] + 0.5

    assert inni(r["ml"], ring), ("Min liste utenfor ringen", r["ml"], ring)
    assert inni(r["oppsett"], ring), ("oppsettet utenfor ringen", r["oppsett"], ring)
    boks = r["boks"]
    overlapp = ring[2] < boks[3] and ring[3] > boks[2] and ring[0] < boks[1] and ring[1] > boks[0]
    assert not overlapp or ring[1] - ring[0] > boks[0], (ring, boks)


# --- Steg 18: den lille ringen tar bare «‹Måned› samlet» (svaret 13.12 kl. 12:38) --

STEG_18 = r"""
await visPaaNytt(INDEKSEN, ADRESSEN);
const sterk = document.querySelector("#signalet-dag-for-dag p.maanedssum strong");
ferdig({sterk: sterk ? R(sterk) : null, smaa: Array.from(document.querySelectorAll(".omvisning-ring.liten")).map(R),
        boks: R(document.querySelector(".omvisning")), hoeyde: innerHeight});
"""
# Luften rundt det ringede er høyst O.LUFT i hjelp.js.
LUFT = 8


@pytest.mark.parametrize(("bredde", "hoeyde"), [(1280, 800), (1366, 768), (1920, 1080)])
def test_steg_18_den_lille_ringen_tar_bare_maaned_samlet(versjon, tmp_path, bredde, hoeyde):
    """Ville feilet hvis den lille ringen i steg 18 tok med teksten etter
    «‹Måned› samlet:», som sammenslåingen i AK25 (27d7853d) gjorde, så den gikk
    inn under boksen, eller hvis ringen manglet (svaret 13.12 kl. 12:38, som
    svaret 11.12 kl. 11:20)."""
    navn, k = versjon
    aksjen = dataene(k.get("/").data.decode("utf-8"))["aksjen"]
    r = _ett_steg(k, tmp_path, aksjen, 18, bredde, hoeyde, STEG_18)
    sterk = r["sterk"]
    assert sterk, f"ingen «‹Måned› samlet» på {aksjen} i {navn}"
    midt_y, midt_x = (sterk[0] + sterk[1]) / 2, (sterk[2] + sterk[3]) / 2
    rundt = [x for x in r["smaa"] if x[0] <= midt_y <= x[1] and x[2] <= midt_x <= x[3]]
    assert len(rundt) == 1, ("ingen eller flere små ringer rundt «‹Måned› samlet»", sterk, r["smaa"])
    ring = rundt[0]
    assert ring[3] <= sterk[3] + LUFT + SLINGRE, ("ringen tar med teksten etter", ring, sterk)
    assert ring[2] >= sterk[2] - LUFT - SLINGRE, ("ringen tar med noe foran", ring, sterk)
    assert 0 <= ring[0] and ring[1] <= r["hoeyde"], ("ringen utenfor vinduet", ring)
    boks = r["boks"]
    assert not (ring[2] < boks[3] and ring[3] > boks[2] and ring[0] < boks[1] and ring[1] > boks[0]), (ring, boks)


# --- AK33: raden om «i ettertid» på én linje ved 1366 px (svaret 13.12 kl. 12:38) --

RADEN_I_ETTERTID = r"""
await vent(150);
const li = Array.from(document.querySelectorAll("ul.dagforklaring > li")).find((x) => x.querySelector(".dagproeve.ettertid"));
const forklaring = li ? li.querySelector(":scope > span:last-child") : null;
ferdig({linjer: forklaring ? linjer(forklaring) : null, tekst: forklaring ? forklaring.textContent.trim() : null});
"""
UTEN_OMVISNING = (
    "<script>try { localStorage.setItem('ose-omvisning-demo', 'lukket');"
    " localStorage.setItem('ose-omvisning-ekte', 'lukket'); sessionStorage.removeItem('ose-omvisning'); }"
    " catch (e) {}</script>"
)


def test_ak33_raden_i_ettertid_paa_en_linje_ved_1366(versjon, tmp_path):
    """Svaret 13.12 kl. 12:38: tekst F står på én linje ved 1366 px. Feiler
    testen, brukes D, teksten fra før AK33, etter svaret."""
    navn, k = versjon
    aksjen = dataene(k.get("/").data.decode("utf-8"))["aksjen"]
    html = k.get(aksjen).data.decode("utf-8")
    r = _kjoer(html, tmp_path, 1366, 768, HJELP + RADEN_I_ETTERTID, UTEN_OMVISNING)
    assert r["tekst"], f"ingen rad om «i ettertid» på {aksjen} i {navn}"
    assert r["linjer"] == 1, r


# --- Gjennomgangen 14.12: steg 16 uten merker (ECH8) og den tomme lista (TH4) --

UTEN_MERKER = r"""
document.querySelectorAll("svg.graf .signaldag, svg.graf line.justeringsdag").forEach((e) => e.remove());
await visPaaNytt(INDEKSEN, ADRESSEN);
const tittel = document.querySelector(".omvisning h2");
ferdig({tittel: tittel ? tittel.textContent.trim() : null});
"""

UTEN_JUSTERINGSDAG = r"""
document.querySelectorAll("svg.graf line.justeringsdag").forEach((e) => e.remove());
await visPaaNytt(INDEKSEN, ADRESSEN);
const boks = document.querySelector(".omvisning");
const lister = boks ? Array.from(boks.querySelectorAll("ul.omvisning-rader")) : [];
ferdig({tittel: boks ? boks.querySelector("h2").textContent.trim() : null,
        tomme: lister.filter((ul) => !ul.querySelector("li")).map((ul) => ul.getClientRects().length)});
"""


def test_ech8_steg_16_hoppes_over_uten_merker(versjon, tmp_path):
    """Gjennomgangen 14.12 (ECH8): ville feilet hvis steg 16 ble vist når
    grafen verken har en dag med signal eller en justeringsdag, så boksen
    sto nesten tom. Merkene tas bort fra siden før steget vises."""
    _, k = versjon
    aksjen = dataene(k.get("/").data.decode("utf-8"))["aksjen"]
    r = _ett_steg(k, tmp_path, aksjen, 16, 1280, 800, UTEN_MERKER)
    assert r["tittel"] and r["tittel"] != "Merkene på kurslinja", r


def test_th4_en_tom_liste_i_steg_16_tar_ikke_plass(versjon, tmp_path):
    """Gjennomgangen 14.12 (TH4): ville feilet hvis lista der skriptet har
    tatt bort alle radene (justeringsdagen uten strek), tok plass i boksen,
    som uten regelen .omvisning-rader:empty fra BL12."""
    _, k = versjon
    aksjen = dataene(k.get("/").data.decode("utf-8"))["aksjen"]
    r = _ett_steg(k, tmp_path, aksjen, 16, 1280, 800, UTEN_JUSTERINGSDAG)
    if r["tittel"] != "Merkene på kurslinja":
        pytest.fail(f"steg 16 vises ikke: {r}")
    assert r["tomme"] and all(n == 0 for n in r["tomme"]), r
