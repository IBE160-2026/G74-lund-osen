"""Story 8.42, tillegget 11.12 kl. 17:29 (gruppens svar, rådet anbefalte det):
merkene inne i teksten i boksene «Slik leser du …» og i hjelpen bak «?» har
én og samme lave høyde, ikke høyere enn linja, og linjeavstanden i boksen er
jevn. Ikonene i kolonnen til venstre har samme størrelse, ramme og stil.

Boksene: «Slik leser du signalet» på oversikten og i Min liste der (/?vis=min;
siden /min-liste har ingen slik boks), «Slik leser
du børsometeret» og forklaringen over kalenderen på aksjesiden (AK1). Målt i
Edge eller Chrome uten hode, med fremgangsmåten i test_hjelpefeltet.py: ingen
server og ingenting fra nettet (AD-8), ved 390, 1280 og 1920 px bredde, i
demoen og i den ekte versjonen. Testbasen ligger i tmp_path (regel 22).
"""

import os

import pytest

from test_hjelpefeltet import NETTLESER, _kjoer
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401

# Siden og boksene på den. Hjelpen bak «?» måles på alle sidene.
# Min liste på oversikten (/?vis=min) har boksen; siden /min-liste har den
# ikke, men hjelpen bak «?» måles der.
BOKSENE = {
    "/": ["section.slik-leser"],
    "/?vis=min": ["section.slik-leser"],
    "/min-liste?vis=alle": [],
    "/boersometer": ["section.slik-leser"],
    "/aksje/BRFE": ["ul.dagforklaring"],
}
BREDDENE = [390, 1280, 1920]
# Så mye to mål kan skille seg og fortsatt være like (avrunding i px).
SLINGRE = 0.6

# Måler hver boks og hvert hjelpevindu med merker. For hver tekstblokk (en
# rad i boksen, et avsnitt i hjelpen) står grunnlinjene til linjene, målt som
# bunnen av teksten utenfor merkene, og for hvert merke høyden og linjehøyden
# i blokka. «ikoner» er feltene i kolonnen til venstre.
MAALINGEN = r"""
const MERKER = '.brikke, .retningspille, .pille';
const UTENFOR = '.brikke, .retningspille, .pille, .styrketall, strong, h2, h3, .skjult, .grenser, ' +
                '.symbolfelt, .dagmerker, button, .merkefelt, .hjelpemerke';
function linjehoeyde(el) {
  const s = getComputedStyle(el);
  const lh = parseFloat(s.lineHeight);
  return isNaN(lh) ? null : lh;
}
function grunnlinjer(blokk) {
  const b = [];
  const gaa = document.createTreeWalker(blokk, NodeFilter.SHOW_TEXT);
  for (let n = gaa.nextNode(); n; n = gaa.nextNode()) {
    if (!n.data.trim() || n.parentElement.closest(UTENFOR)) continue;
    const r = document.createRange();
    r.selectNodeContents(n);
    for (const k of r.getClientRects()) if (k.width > 1 && k.height > 1) b.push(k.bottom);
  }
  b.sort((x, y) => x - y);
  const u = [];
  for (const v of b) if (!u.length || v - u[u.length - 1] > 1) u.push(v);
  return u;
}
function merkene(blokk, navn) {
  const ut = [];
  for (const m of blokk.querySelectorAll(MERKER)) {
    if (m.closest('.symbolfelt') || m.parentElement.closest(MERKER)) continue;
    const r = m.getBoundingClientRect();
    if (r.height < 1) continue;
    ut.push({hvor: navn, merke: m.className + ' ' + m.textContent.trim().slice(0, 12),
             h: r.height, linje: linjehoeyde(blokk)});
  }
  return ut;
}
function ikoner(boks) {
  return [...boks.querySelectorAll('.symbolfelt')].map((f) => {
    const r = f.getBoundingClientRect();
    const s = getComputedStyle(f);
    return {b: r.width, h: r.height, hjoerne: s.borderTopLeftRadius, bakgrunn: s.backgroundColor,
            ramme: s.borderTopWidth + ' ' + s.borderTopStyle + ' ' + s.borderTopColor};
  });
}
function blokkene(boks) {
  if (boks.matches('section.slik-leser')) return [...boks.querySelectorAll(':scope > ul > li > span:last-child')];
  if (boks.matches('ul.dagforklaring')) return [...boks.querySelectorAll('.dagkort > p, .daglangt > p > span:last-child')];
  return [...boks.querySelectorAll('p')];
}
function maal(boks, navn) {
  const blokker = blokkene(boks).map((b, i) => ({hvor: navn + ' ' + i, grunnlinjer: grunnlinjer(b)}));
  const m = [];
  for (const b of blokkene(boks)) m.push(...merkene(b, navn));
  if (boks.matches('ul.dagforklaring')) {
    // Merkene står foran teksten i hver rad (AK1), og linja er tekstens.
    // Story 8.61: i kortene står de øverst, og linja er avsnittet under.
    for (const del of boks.querySelectorAll('.dagkort, .daglangt > p')) {
      for (const x of merkene(del.querySelector('.dagmerker'), navn)) {
        x.linje = linjehoeyde(del.lastElementChild);
        m.push(x);
      }
    }
  }
  // Radene med et merke først i hjelpen: avstanden fra den siste linja i en
  // rad til den første i neste, når radene står etter hverandre.
  const rader = [];
  let rekke = [];
  for (const p of boks.querySelectorAll('p')) {
    if (p.classList.contains('merkerad') && p.previousElementSibling === rekke[rekke.length - 1]) rekke.push(p);
    else { if (rekke.length > 1) rader.push(rekke); rekke = p.classList.contains('merkerad') ? [p] : []; }
  }
  if (rekke.length > 1) rader.push(rekke);
  const radlinjer = rader.map((r) => {
    const g = r.map((p) => grunnlinjer(p)).filter((x) => x.length);
    return g.slice(1).map((x, i) => x[0] - g[i][g[i].length - 1]);
  });
  return {navn, blokker, merker: m, ikoner: ikoner(boks), radlinjer};
}
const ut = {boksene: [], hjelpen: []};
for (const velger of BOKSENE) {
  const boks = document.querySelector(velger);
  ut.boksene.push(boks ? maal(boks, velger) : {navn: velger, mangler: true});
}
for (const v of document.querySelectorAll('.hjelpevindu')) {
  if (!v.querySelector('.merkefelt')) continue;
  v.showPopover();
  ut.hjelpen.push(maal(v, '#' + v.id));
  v.hidePopover();
}
ferdig(ut);
"""


def maalingen(velgerne: list[str]) -> str:
    import json

    return f"const BOKSENE = {json.dumps(velgerne)};" + MAALINGEN


def avvikene(r: dict) -> list:
    """Det som ikke stemmer med tillegget, som en liste (tom når alt stemmer)."""
    feil = []
    alle = r["boksene"] + r["hjelpen"]
    for b in r["boksene"]:
        if b.get("mangler"):
            feil.append(("boksen mangler", b["navn"]))
    hoeyder = []
    for b in alle:
        if b.get("mangler"):
            continue
        for m in b["merker"]:
            hoeyder.append(m["h"])
            if m["linje"] is None or m["h"] > m["linje"] + SLINGRE:
                feil.append(("merket er høyere enn linja", b["navn"], m["merke"], round(m["h"], 2), m["linje"]))
        for blokk in b["blokker"]:
            g = blokk["grunnlinjer"]
            avstander = [round(y - x, 2) for x, y in zip(g, g[1:], strict=False)]
            if avstander and max(avstander) - min(avstander) > SLINGRE:
                feil.append(("ujevn linjeavstand", blokk["hvor"], avstander))
        for rad in b["radlinjer"]:
            avstander = [round(a, 2) for a in rad]
            if avstander and max(avstander) - min(avstander) > SLINGRE:
                feil.append(("ujevn avstand mellom radene", b["navn"], avstander))
        ikoner = b["ikoner"]
        if ikoner:
            for felt in ("b", "h"):
                verdier = [i[felt] for i in ikoner]
                if max(verdier) - min(verdier) > SLINGRE:
                    feil.append(("ikonene er ulike store", b["navn"], felt, verdier))
            for felt in ("hjoerne", "bakgrunn", "ramme"):
                if len({i[felt] for i in ikoner}) > 1:
                    feil.append(("ikonene har ulik stil", b["navn"], felt, [i[felt] for i in ikoner]))
    if hoeyder and max(hoeyder) - min(hoeyder) > SLINGRE:
        feil.append(("merkene har ulik høyde", sorted({round(h, 2) for h in hoeyder})))
    return feil


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("bredde", BREDDENE)
@pytest.mark.parametrize("adresse", list(BOKSENE))
def test_merkene_og_linjene(versjon, tmp_path, adresse, bredde):
    """Ville feilet før tillegget: merkene i teksten var 24 px (brikkene og
    retningen) og høyere enn linja på 19,6 px i boksen på oversikten, så
    linjene med et merke sto lenger fra hverandre, og ikonet for +1, 0 og -1
    var høyere enn de andre ikonene."""
    side = versjon.get(adresse).get_data(as_text=True)
    r = _kjoer(side, tmp_path, bredde, maalingen(BOKSENE[adresse]))
    # Testen måler noe: boksen har merker og linjer, og hjelpen har vinduer
    # med merker.
    assert all(b.get("merker") for b in r["boksene"]), r["boksene"]
    assert any(len(blokk["grunnlinjer"]) > 1 for b in r["boksene"] + r["hjelpen"] for blokk in b["blokker"])
    assert r["hjelpen"], "ingen hjelpevinduer med merker"
    assert avvikene(r) == []
