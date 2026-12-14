"""Story 8.45: stjernen lar siden stå (AK35 fra 8.44).

Svaret etter stjernen med og uten plass=lagret, og nettlesertestene, prøvd i
Edge eller Chrome uten hode med fremgangsmåten i test_hjelpefeltet.py: ingen
server og ingenting fra nettet (AD-8). Sidene er fra demoen i en testbase i
tmp_path (regel 22).

Nettlesertestene måler neste side i testskriptets lytter på «load», etter
skriftene og etter at skriptet har rettet plassen, og igjen 400 ms etter.
Målingen venter ikke på en fast tid først. requestAnimationFrame to ganger
holder ikke her: med --virtual-time-budget kom det andre skjermbildet
sjelden (målt 13.12 kl. 14:05–14:09, se spesifikasjonen 8.45).

Rettet 2026-12-14 (gjennomgangen, BL2 og TH3): testskriptets lytter på
«load» går før skriptets, fordi hjelp.js lastes med defer. Målingen venter
derfor én setTimeout, så den kommer etter at skriptet har rettet plassen ved
«load». test_hjulet_stopper_rettingen prøver at plassen rettes med en gang
skriptet kjører, og at den ikke rettes etter at brukeren har rullet.
"""

from pathlib import Path

import pytest

from demo import MERKET_I_DEMOEN
from test_hjelpefeltet import _kjoer
from test_omvisningen_8_37c import _klient, demomal, klient  # noqa: F401

ROT = Path(__file__).resolve().parent.parent


def _merk(klient, symbol: str, til: str, tilbake: str, **ekstra) -> str:  # noqa: F811
    svar = klient.post("/min-liste/merk", data={"symbol": symbol, "til": til, "tilbake": tilbake, **ekstra})
    assert svar.status_code == 303
    return svar.headers["Location"]


# --- AK3: svaret uten anker når skriptet har lagret plassen ---------------------


def test_uten_ankeret_naar_plassen_er_lagret(klient):  # noqa: F811
    """Ville feilet hvis svaret hadde ankeret også når skriptet har lagret
    plassen, både når raden står og når den blir borte."""
    inn = _merk(klient, "HVDO", "merk", "/", plass="lagret")
    assert "#" not in inn, inn
    ut = _merk(klient, "BRFE", "fjern", "/min-liste", plass="lagret")
    assert "#" not in ut, ut


def test_med_ankeret_uten_skriptet(klient):  # noqa: F811
    """Ville feilet hvis stjernen uten skriptet mistet ankeret: til raden, og
    til «Aksjene» når raden blir borte, som før."""
    assert _merk(klient, "HVDO", "merk", "/").endswith("#rad-HVDO")
    assert _merk(klient, "BRFE", "fjern", "/min-liste").endswith("#aksjetoppen")
    # En annen verdi enn «lagret» gir ankeret som før.
    assert _merk(klient, "HVDO", "fjern", "/", plass="nei").endswith("#rad-HVDO")


# --- AK2 og AK4: skriptet, og plassen som er lagret (TH1) -------------------------


def test_skriptet_leser_plassen_med_en_gang_og_venter_ikke():
    """Et søk i teksten til skriptet. Ville feilet hvis skriptet for stjernen
    ventet på skjermbilder (requestAnimationFrame) eller faste tider
    (setTimeout), ikke rettet plassen når skriftene er lastet og ved «load»,
    ikke brukte performance.timeOrigin, eller ikke la plass=lagret i
    skjemaet. Rettet 2026-12-14 (gjennomgangen, BL3): docstringen lovet også
    at testen ville feilet hvis skriptet brukte en plass lagret etter at
    siden ble åpnet, men det sjekker ikke et tekstsøk. Det er prøvd i
    nettleseren i test_plassen_som_er_lagret (TH1)."""
    js = (ROT / "src" / "static" / "hjelp.js").read_text(encoding="utf-8")
    blokk = js[js.index('const NOEKKEL = "ose-stjernen";') :]
    assert "performance.timeOrigin" in blokk
    assert "setTimeout" not in blokk and "requestAnimationFrame" not in blokk
    assert "document.fonts" in blokk and '"load"' in blokk
    assert 'name = "plass"' in blokk and '"lagret"' in blokk


# Gjennomgangen 14.12 (TH1): en plass i sessionStorage før skriptet kjører.
# Står i <head> før hjelp.js, som lastes med defer. HVDO er den niende raden
# på oversikten og står langt under 150 px i vinduet når siden åpnes ved
# 390 px. Tidene er i forhold til når siden selv ble åpnet
# (performance.timeOrigin) og klokka (Date.now()) når plassen lagres. sti er
# stien plassen ble lagret for (BL4), og ekstra går etter at plassen er lagret.
PLASSEN = r"""<script>
sessionStorage.setItem('ose-stjernen', JSON.stringify({id: 'rad-HVDO', topp: 150, over: 'rad-HVLK',
  overTopp: 100, tid: Date.now() + %(tid)d, aapnet: performance.timeOrigin + %(aapnet)d, sti: %(sti)s}));
%(ekstra)s
</script>"""

# Målt etter skriptets lytter på «load» (setTimeout), og etter skriftene.
MAAL_PLASSEN = r"""
await new Promise((r) => setTimeout(r, 0));
const tr = document.getElementById('rad-HVDO').closest('tr');
ferdig({topp: tr.getBoundingClientRect().top, y: scrollY, ligger: sessionStorage.getItem('ose-stjernen') !== null});
"""

# tid og aapnet i ms, om plassen brukes, og om den ligger igjen etterpå.
# Stien er denne sidens, og ingenting går etter at plassen er lagret, når
# ikke tilfellet sier noe annet (TILLEGG).
TILFELLENE = {
    # Lagret på siden før, ett sekund før denne siden ble åpnet.
    "fra siden foer": (0, -1000, True, False),
    # Lagret etter at siden selv ble åpnet: ment for neste side (AK2).
    "lagret av siden selv": (0, 0, False, True),
    "20 s gammel": (-20000, -1000, True, False),
    # Eldre enn 30 s: slettes og brukes ikke.
    "31 s gammel": (-31000, -1000, False, False),
    # Gjennomgangen 14.12 (BL4, ECH3): lagret for en annen side, eller denne
    # siden er åpnet med et anker. Slettes og brukes ikke.
    "en annen side": (0, -1000, False, False),
    "med et anker": (0, -1000, False, False),
}
TILLEGG = {
    "en annen side": {"sti": "'/en-annen-side'"},
    # Ingen rad har id-en, så nettleseren ruller ikke selv.
    "med et anker": {"ekstra": "location.hash = 'ingen-slik-rad';"},
}


@pytest.mark.parametrize("tilfellet", list(TILFELLENE))
def test_plassen_som_er_lagret(klient, tmp_path, tilfellet):  # noqa: F811
    """Gjennomgangen 14.12 (TH1): skriptet bruker og sletter en plass som er
    lagret før siden ble åpnet og er yngre enn 30 s, sletter en eldre uten å
    bruke den, og lar en plass som er lagret etter at siden ble åpnet, ligge
    til neste side. Ville feilet hvis tidsvakta (aapnet mot
    performance.timeOrigin), slettingen (removeItem) eller grensen på 30 s
    ble tatt bort, eller grensen var under 20 s eller over 31 s.
    Gjennomgangen 14.12 (BL4, ECH3): en plass som er lagret for en annen
    side, eller når siden er åpnet med et anker, slettes og brukes ikke.
    Ville feilet med skriptet fra 8.45, som brukte plassen på hvilken som
    helst side innen 30 s."""
    tid, aapnet, brukt, ligger = TILFELLENE[tilfellet]
    ledd = {"tid": tid, "aapnet": aapnet, "sti": "location.pathname", "ekstra": ""} | TILLEGG.get(tilfellet, {})
    side = klient.get("/").get_data(as_text=True)
    r = _kjoer(side, tmp_path, 390, MAAL_PLASSEN, foer=PLASSEN % ledd)
    assert r["ligger"] is ligger, (tilfellet, r)
    if brukt:
        assert abs(r["topp"] - 150) <= 1, (tilfellet, r)
    else:
        assert r["y"] == 0 and r["topp"] > 151, (tilfellet, r)


# Gjennomgangen 14.12 (BL2, TH3): plassen fra siden før, som i
# test_plassen_som_er_lagret. Ved DOMContentLoaded, etter at hjelp.js har
# kjørt (defer), måles raden, og så «ruller brukeren» 80 px med hjulet.
# Forankringen av rullingen er slått av, så bare skriptet kan flytte siden.
HJULET = r"""<style>html { overflow-anchor: none; }</style><script>
sessionStorage.setItem('ose-stjernen', JSON.stringify({id: 'rad-HVDO', topp: 150, over: 'rad-HVLK',
  overTopp: 100, tid: Date.now(), aapnet: performance.timeOrigin - 1000, sti: location.pathname}));
document.addEventListener('DOMContentLoaded', () => {
  const r = {straks: document.getElementById('rad-HVDO').closest('tr').getBoundingClientRect().top};
  window.dispatchEvent(new WheelEvent('wheel'));
  window.scrollBy(0, 80);
  r.y = scrollY;
  sessionStorage.setItem('test-hjulet', JSON.stringify(r));
});
</script>"""

MAAL_HJULET = r"""
await new Promise((r) => setTimeout(r, 0));
const r = JSON.parse(sessionStorage.getItem('test-hjulet'));
r.ved_load = scrollY;
await vent(400);
r.senere = scrollY;
ferdig(r);
"""


def test_hjulet_stopper_rettingen(klient, tmp_path):  # noqa: F811
    """Gjennomgangen 14.12 (BL2, TH3), AK4: skriptet retter plassen med en
    gang det kjører, før DOMContentLoaded, og retter den ikke igjen når
    skriftene er lastet eller ved «load» etter at brukeren har rullet med
    hjulet. Ville feilet hvis skriptet ikke lyttet på hjulet (prøvd med en
    mutant 14.12 kl. 01:12).
    Rettet 2026-12-14: det sto også at testen ville feilet hvis skriptet
    ventet til skriftene med å rette plassen. Uten juster() med en gang
    besto den (mutanten kl. 01:12), trolig fordi document.fonts.ready alt
    var løst, så rettingen etter skriftene gikk før DOMContentLoaded. Testen
    skiller altså ikke de to."""
    side = klient.get("/").get_data(as_text=True)
    r = _kjoer(side, tmp_path, 390, MAAL_HJULET, foer=HJULET)
    assert abs(r["straks"] - 150) <= 1, r
    assert r["y"] > 0, r
    assert abs(r["ved_load"] - r["y"]) <= 1 and abs(r["senere"] - r["y"]) <= 1, r


# --- AK1, AK5 og AK6: stjernen lar siden stå -----------------------------------

# Den første siden: raden rulles til midten, plassen måles, og skjemaet
# sendes. Skjemaet sendes ikke herfra: hendelsen går, og neste side er svaret.
SEND = r"""
const skjema = document.getElementById('rad-%(symbol)s');
const tr = skjema.closest('tr');
tr.scrollIntoView({block: 'center'});
const alle = Array.from(document.querySelectorAll('tr [id^="rad-"]')).map((el) => el.closest('tr'));
// Raden over, eller raden under når raden er øverst (BRFE i demoen). nabo
// sier hvilken (gjennomgangen 14.12, TH2).
const nabo = alle[alle.indexOf(tr) - 1] ? 'over' : 'under';
const over = alle[alle.indexOf(tr) - 1] || alle[alle.indexOf(tr) + 1];
sessionStorage.setItem('test-foer', JSON.stringify({topp: tr.getBoundingClientRect().top,
  over: over.querySelector('[id^="rad-"]').id, overTopp: over.getBoundingClientRect().top, nabo}));
skjema.addEventListener('submit', (e) => e.preventDefault());
skjema.dispatchEvent(new Event('submit', {bubbles: true, cancelable: true}));
// AK3: skriptet legger plass=lagret i skjemaet.
const plass = skjema.querySelector('input[name="plass"]');
sessionStorage.setItem('test-plass', plass ? plass.value : '');
// Gjennomgangen 14.12 (BL4): skriptet lagrer stien plassen er ment for. Appen
// sender tilbake til samme sti, men i testen er svaret neste.html.
const lagret = JSON.parse(sessionStorage.getItem('ose-stjernen'));
if (lagret) {
  sessionStorage.setItem('test-sti', lagret.sti === location.pathname ? 'denne' : String(lagret.sti));
  lagret.sti = new URL('neste.html', location.href).pathname;
  sessionStorage.setItem('ose-stjernen', JSON.stringify(lagret));
}
location.href = 'neste.html%(hash)s';
"""

# AK5: står i <head> før hjelp.js, så skjemaet sendes ved «load» før
# skriptets egen lytter på «load» har gått, og før skriftene er lastet.
STRAKS = "<script>addEventListener('load', () => {" + SEND + "});</script>"

# Neste side måles i testskriptets lytter på «load», etter at skriftene er
# lastet. Skriptet for stjernen retter plassen når det kjører, når skriftene
# er lastet og ved «load». Plassen måles også 400 ms etter, som i 8.44, så et
# hopp etterpå blir fanget.
# Rettet 2026-12-14 (gjennomgangen, BL2 og TH3): det sto at skriptets lyttere
# går før testskriptets. Testskriptet står nederst på siden og legger til
# lytteren sin på «load» før hjelp.js, som lastes med defer, så den går
# først. Målingen venter derfor én setTimeout, til skriptets lytter har gått.
ETTER = r"""
await new Promise((r) => setTimeout(r, 0));
const foer = JSON.parse(sessionStorage.getItem('test-foer'));
const finn = (id) => { const el = document.getElementById(id); const tr = el && el.closest('tr');
                      return tr && tr.getClientRects().length ? tr : null; };
const maal = () => {
  const tr = finn('rad-%(symbol)s');
  const r = tr ? {raden: true, topp: tr.getBoundingClientRect().top, foer: foer.topp}
               : {raden: false, topp: finn(foer.over).getBoundingClientRect().top, foer: foer.overTopp};
  r.i_vinduet = r.topp >= 0 && r.topp < innerHeight;
  r.y = scrollY;
  return r;
};
const r = maal();
await vent(400);
r.senere = maal();
r.plass = sessionStorage.getItem('test-plass');
r.sti = sessionStorage.getItem('test-sti');
r.nabo = foer.nabo;
ferdig(r);
"""

ADRESSENE = [
    ("/", "HVDO"),
    ("/", "BRFE"),
    ("/min-liste?vis=alle", "HVDO"),
    ("/min-liste", "BRFE"),
    # Gjennomgangen 14.12 (TH2, AKF3): NLYS er merket og står midt i Min
    # liste, så raden over brukes når raden blir borte. Og oversikten med
    # «Min liste» (/?vis=min), der raden også blir borte.
    ("/min-liste", "NLYS"),
    ("/?vis=min", "BRFE"),
    ("/?vis=min", "NLYS"),
]
# Der raden blir borte når en merket aksje tas ut.
BARE_MIN_LISTE = ("/min-liste", "/?vis=min")


def _trykk(klient, tmp_path, bredde: int, adresse: str, symbol: str, straks: bool) -> dict:  # noqa: F811
    foer = klient.get(adresse).get_data(as_text=True)
    # BRFE og NLYS er merket i demoen og tas ut; HVDO er ikke merket og tas inn.
    til = "fjern" if symbol in MERKET_I_DEMOEN else "merk"
    # Skjemaet sendes med plass=lagret, som skriptet legger i det (r["plass"]).
    data = {"symbol": symbol, "til": til, "tilbake": adresse, "plass": "lagret"}
    svar = klient.post("/min-liste/merk", data=data)
    assert svar.status_code == 303
    sti, _, anker = svar.headers["Location"].partition("#")
    etter = klient.get(sti).get_data(as_text=True)
    ledd = {"symbol": symbol, "hash": f"#{anker}" if anker else ""}
    if straks:
        return _kjoer(foer, tmp_path, bredde, "", foer=STRAKS % ledd, neste=(etter, ETTER % ledd))
    return _kjoer(foer, tmp_path, bredde, SEND % ledd, neste=(etter, ETTER % ledd))


def _sjekk(r: dict, adresse: str, symbol: str, bredde: int) -> None:
    hva = (adresse, symbol, bredde)
    assert r["plass"] == "lagret", (*hva, r)
    # Gjennomgangen 14.12 (BL4): plassen er lagret for stien til siden.
    assert r["sti"] == "denne", (*hva, r)
    # Gjennomgangen 14.12 (TH2): raden blir borte bare når en merket aksje tas
    # ut uten «Alle», og da måles raden over, eller raden under når raden er
    # øverst (BRFE).
    borte = symbol in MERKET_I_DEMOEN and adresse in BARE_MIN_LISTE
    assert r["raden"] is not borte and r["senere"]["raden"] is not borte, (*hva, r)
    if borte:
        assert r["nabo"] == ("under" if symbol == "BRFE" else "over"), (*hva, r)
    for maaling in (r, r["senere"]):
        assert abs(maaling["topp"] - maaling["foer"]) <= 1, (*hva, r)
        assert maaling["i_vinduet"], (*hva, r)


@pytest.mark.parametrize("bredde", [390, 1280])
@pytest.mark.parametrize("adresse, symbol", ADRESSENE)
def test_stjernen_lar_siden_staa(klient, tmp_path, bredde, adresse, symbol):  # noqa: F811
    """AK1 og AK6 (AK35 i 8.44): raden, eller raden over når raden blir borte
    (BRFE ut av Min liste uten «Alle»; raden under når den er øverst), står på
    samme sted i vinduet før og etter trykket (±1 px), og raden står i
    vinduet, ved «load» og 400 ms etter. Ville feilet med siden ved raden
    (#rad-…), ved #aksjetoppen eller øverst. Gjennomgangen 14.12 (TH2,
    AKF3): også NLYS ut av Min liste, der raden over brukes, og BRFE og NLYS
    ut av oversikten med «Min liste» (/?vis=min). Ville feilet hvis skriptet
    brukte raden under når det finnes en rad over."""
    _sjekk(_trykk(klient, tmp_path, bredde, adresse, symbol, straks=False), adresse, symbol, bredde)


@pytest.mark.parametrize("bredde", [390, 1280])
@pytest.mark.parametrize("adresse, symbol", ADRESSENE)
def test_stjernen_sendt_straks_ved_load(klient, tmp_path, bredde, adresse, symbol):  # noqa: F811
    """AK5: sendes stjerneskjemaet straks ved «load», før skriptets egen
    lytter og før skriftene, står neste side likevel riktig. Ville feilet med
    skriptet fra 8.44, som leste og slettet plassen i et skjermbilde etter
    «load», så siden der stjernen ble trykket, kunne ta plassen som var ment
    for neste side, og neste side ble rettet først etter «load» (analysen
    13.12 kl. 11:42)."""
    _sjekk(_trykk(klient, tmp_path, bredde, adresse, symbol, straks=True), adresse, symbol, bredde)


# --- Gjennomgangen 14.12 (ECH1, BL1, AKF2): den siste raden tas ut --------------

# Bare én aksje står i Min liste, og den tas ut. Uten en rad over eller under
# lagrer skriptet ingen plass og legger ikke plass=lagret i skjemaet, så appen
# sender tilbake til #aksjetoppen, som uten skriptet.
SEND_DEN_SISTE = r"""
const skjema = document.getElementById('rad-%(symbol)s');
skjema.addEventListener('submit', (e) => e.preventDefault());
skjema.dispatchEvent(new Event('submit', {bubbles: true, cancelable: true}));
const plass = skjema.querySelector('input[name="plass"]');
sessionStorage.setItem('test-plass', plass ? plass.value : '');
sessionStorage.setItem('test-lagret', sessionStorage.getItem('ose-stjernen') === null ? 'nei' : 'ja');
location.href = 'neste.html%(hash)s';
"""

# Neste side står ved ankeret: der nettleseren ruller #aksjetoppen til, med
# scroll-margin og scroll-padding, og ikke lenger ned enn siden rekker. Målt
# etter skriptets lytter på «load» (setTimeout), og igjen 400 ms etter.
ETTER_DEN_SISTE = r"""
await new Promise((r) => setTimeout(r, 0));
const maal = () => {
  const el = document.getElementById('aksjetoppen');
  const marg = (parseFloat(getComputedStyle(el).scrollMarginTop) || 0) +
               (parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0);
  const maks = document.documentElement.scrollHeight - innerHeight;
  return {y: scrollY, ventet: Math.max(0, Math.min(maks, el.getBoundingClientRect().top + scrollY - marg))};
};
const r = maal();
await vent(400);
r.senere = maal();
r.plass = sessionStorage.getItem('test-plass');
r.lagret = sessionStorage.getItem('test-lagret');
ferdig(r);
"""


@pytest.mark.parametrize("bredde", [390, 1280])
@pytest.mark.parametrize("adresse", ["/min-liste", "/?vis=min"])
def test_den_siste_raden_tas_ut(klient, tmp_path, bredde, adresse):  # noqa: F811
    """Gjennomgangen 14.12 (ECH1, BL1, AKF2): står bare én aksje i Min liste
    og den tas ut, finnes ingen rad over eller under. Da lagrer skriptet
    ingen plass og legger ikke plass=lagret i skjemaet, så svaret kommer med
    #aksjetoppen, og siden står ved tabellen som før 8.45. Ville feilet med
    rettingen fra 8.45, som la plass=lagret i skjemaet også uten en rad å
    holde fast i, så svaret kom uten anker og siden sto øverst."""
    for symbol in MERKET_I_DEMOEN[1:]:
        _merk(klient, symbol, "fjern", adresse)
    foer = klient.get(adresse).get_data(as_text=True)
    assert foer.count('class="stjerne"') == 1 and 'id="rad-BRFE"' in foer
    sti, _, anker = _merk(klient, "BRFE", "fjern", adresse).partition("#")
    assert anker == "aksjetoppen"
    etter = klient.get(sti).get_data(as_text=True)
    assert 'id="aksjetoppen"' in etter
    ledd = {"symbol": "BRFE", "hash": "#aksjetoppen"}
    r = _kjoer(foer, tmp_path, bredde, SEND_DEN_SISTE % ledd, neste=(etter, ETTER_DEN_SISTE))
    assert r["plass"] == "" and r["lagret"] == "nei", (adresse, bredde, r)
    for maaling in (r, r["senere"]):
        assert abs(maaling["y"] - maaling["ventet"]) <= 1, (adresse, bredde, r)


# --- Gjennomgangen 14.12 (TH6): andre skjemaer ----------------------------------

# Sender hvert av skjemaene uten å gå videre, og fører om skjemaet fikk
# plass=lagret og om noen plass ble lagret.
ANDRE_SKJEMAER = r"""
const ut = JSON.parse(sessionStorage.getItem('test-skjemaene') || '[]');
for (const skjema of document.querySelectorAll('%(velger)s')) {
  skjema.addEventListener('submit', (e) => e.preventDefault());
  skjema.dispatchEvent(new Event('submit', {bubbles: true, cancelable: true}));
  ut.push({skjema: '%(velger)s', plass: !!skjema.querySelector('input[name="plass"]'),
           lagret: sessionStorage.getItem('ose-stjernen') !== null});
}
sessionStorage.setItem('test-skjemaene', JSON.stringify(ut));
%(videre)s
"""


def test_andre_skjemaer_faar_ikke_plassen(klient, tmp_path):  # noqa: F811
    """Gjennomgangen 14.12 (TH6): «Lagre og følg med» på aksjesiden og
    «Bytt inn» på «Følg en aksje» får ikke plass=lagret, og ingen plass
    lagres, så de lander som før (spørsmål 25 i 8.44). Ville feilet hvis
    skriptet tok med andre skjemaer enn stjernene i en tabellrad. Ingen av
    disse står i en tabellrad, så testen feiler ikke hvis bare sjekken av
    klassen «stjerne» tas bort.
    Rettet 2026-12-14: testen talte også «Lagre og følg med» i notatpanelet,
    men det står i en <template> og er ikke på siden før skriptet viser
    panelet, så det sendes ikke her."""
    aksjen = klient.get("/aksje/HVDO").get_data(as_text=True)
    folg = klient.get("/folg?kode=NRDE&bytt=HAVR").get_data(as_text=True)
    assert 'name="foelg"' in aksjen and 'class="folgskjema"' in folg
    foerste = {"velger": 'form:has(button[name="foelg"])', "videre": "location.href = 'neste.html';"}
    neste = {"velger": "form.folgskjema", "videre": "ferdig({skjemaene: ut});"}
    r = _kjoer(aksjen, tmp_path, 1280, ANDRE_SKJEMAER % foerste, neste=(folg, ANDRE_SKJEMAER % neste))
    skjemaene = r["skjemaene"]
    assert sum(s["skjema"] == "form.folgskjema" for s in skjemaene) == 1, r
    assert sum(s["skjema"] != "form.folgskjema" for s in skjemaene) >= 1, r
    assert not any(s["plass"] or s["lagret"] for s in skjemaene), r
