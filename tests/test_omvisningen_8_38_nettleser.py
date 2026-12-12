"""Story 8.38: ringene i steg 17 og 20 målt i nettleseren (AK45, AK46).

Som test_omvisningen_8_37c_nettleser.py: siden lages av Flasks testklient
mot demobasen i tmp_path og åpnes fra fila i Edge eller Chrome uten hode,
uten server og uten noe fra nettet (AD-8). Omvisningen startes på steget.
"""

import pytest

from test_omvisningen_8_37c import dataene, demomal, klient  # noqa: F401
from test_omvisningen_8_37c_nettleser import STOERRELSENE, _foer, _kjoer, pytestmark  # noqa: F401

SKRIPTET = """
  window.dispatchEvent(new PageTransitionEvent("pageshow", {persisted: true}));
  await vent(120);
  const r = (el) => { if (!el) return null; const x = el.getBoundingClientRect(); return [x.top, x.bottom, x.left, x.right]; };
  ferdig({
    tittel: document.querySelector(".omvisning h2").textContent,
    store: Array.from(document.querySelectorAll(".omvisning-ring.stor")).map(r),
    maaned: r(document.querySelector("#signalet-dag-for-dag p.maanedssum")),
    overskrift: r(document.getElementById("notater-tittel")),
    uten: r(document.querySelector("#mine-notater > p.uten")),
    hoeyde: innerHeight,
  });
"""


def _inne_i(a, b) -> bool:
    """a ligger helt inne i b, med en halv piksel å gå på."""
    return a[0] >= b[0] - 0.5 and a[1] <= b[1] + 0.5 and a[2] >= b[2] - 0.5 and a[3] <= b[3] + 0.5


def _steget(klient, nr):  # noqa: F811
    oversikten = klient.get("/").data.decode("utf-8")
    aksjen = dataene(oversikten)["aksjen"]
    html = klient.get(aksjen).data.decode("utf-8")
    steg = dataene(html)["steg"]
    i = next(j for j, s in enumerate(steg) if s["nr"] == nr)
    return html, aksjen, i


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE)
def test_steg_17_ringen_tar_med_maaneden(klient, tmp_path, bredde, hoeyde):  # noqa: F811
    """Ville feilet hvis linja «‹Måned› samlet» lå utenfor den store ringen,
    som før 8.38 (AK45)."""
    html, aksjen, i = _steget(klient, 18)
    r = _kjoer(html, tmp_path, bredde, hoeyde, SKRIPTET, _foer(aksjen, i, aksjen))
    assert r["tittel"] == "Hva skjedde dag for dag?"
    assert r["maaned"] and r["store"]
    assert any(_inne_i(r["maaned"], ring) for ring in r["store"]), r


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE)
def test_steg_20_overskriften_over_ringen(klient, tmp_path, bredde, hoeyde):  # noqa: F811
    """Ville feilet hvis rullingen ikke viste overskriften «Mine notater» over
    ringen, eller ringen kuttet linja «Ingen notater for … ennå.» (AK46)."""
    html, aksjen, i = _steget(klient, 21)
    r = _kjoer(html, tmp_path, bredde, hoeyde, SKRIPTET, _foer(aksjen, i, aksjen))
    assert r["tittel"] == "Notatene: skriv ned hva du tenker"
    assert r["overskrift"] and r["store"]
    ring = r["store"][0]
    assert r["overskrift"][0] >= 0 and r["overskrift"][1] <= ring[0] + 0.5, r
    if r["uten"]:
        assert _inne_i(r["uten"], ring), r


# Gjennomgangen av 8.38 (ECH12): KI-oppsettet gjør delene i steg 9 og 16 høyere.
OPPSETTET = """
  window.dispatchEvent(new PageTransitionEvent("pageshow", {persisted: true}));
  await vent(120);
  const r = (el) => { if (!el) return null; const x = el.getBoundingClientRect(); return [x.top, x.bottom, x.left, x.right]; };
  ferdig({
    store: Array.from(document.querySelectorAll(".omvisning-ring.stor")).map(r),
    oppsettet: r(document.querySelector(".ki-oppsett")),
    minListe: r(document.querySelector("#boersdagen-kort-fortalt .min-liste-linje")),
    boks: r(document.querySelector(".omvisning")),
  });
"""


@pytest.mark.parametrize(("bredde", "hoeyde"), [(1366, 768), (390, 844)])
@pytest.mark.parametrize(("nr", "oversikten"), [(9, True)])
def test_ringen_rundt_ki_oppsettet(klient, tmp_path, bredde, hoeyde, nr, oversikten):  # noqa: F811
    """ECH12: med KI-oppsettet rundet den store ringen i steg 9 hele delen og
    gikk under boksen. Nå ringer den bare oppsettet. Ville feilet med ringen
    rundt hele delen; går ringen under boksen, er det fordi oppsettet alene er
    høyere enn plassen over boksen. Steg 16 ringer hele delen som før: med bare
    oppsettet gikk ringen 5 px inn under boksen ved 1920 px (CI 10.12).
    Story 8.44 (AK41, beskjeden 12.12 kl. 16:18): ringen tar også med linja om
    Min liste under oppsettet, når den står der."""
    side = klient.get("/").data.decode("utf-8")
    aksjen = dataene(side)["aksjen"]
    adresse = "/" if oversikten else aksjen
    html = side if oversikten else klient.get(aksjen).data.decode("utf-8")
    i = next(j for j, s in enumerate(dataene(html)["steg"]) if s["nr"] == nr)
    assert 'class="ki-oppsett"' in html
    r = _kjoer(html, tmp_path, bredde, hoeyde, OPPSETTET, _foer(adresse, i, aksjen))
    o, boks = r["oppsettet"], r["boks"]
    assert len(r["store"]) == 1, r
    ring = r["store"][0]
    luft = 12
    bunn = max(o[1], r["minListe"][1]) if r["minListe"] else o[1]
    assert ring[0] >= o[0] - luft and ring[1] <= bunn + luft, (nr, bredde, ring, o, r["minListe"])
    overlapp = ring[2] < boks[3] and ring[3] > boks[2] and ring[0] < boks[1] and ring[1] > boks[0]
    # Som «hel» i test_ringene_og_knappene: en ring høyere enn plassen over boksen.
    assert not overlapp or ring[1] - ring[0] > boks[0], (nr, bredde, hoeyde, ring, boks)


# Gjennomgangen av 8.38 (09.12–10.12), de lave funnene i PR 2.
STEG_27 = """
  await vent(80);
  const boks = document.querySelector(".omvisning");
  const kopiene = Array.from(boks.querySelectorAll("ul.omvisning-klon")).filter((ul) => ul.closest(".omsetningsfilter-kopi, .forklaring, .merket"));
  const omsetning = Array.from(boks.querySelectorAll("ul.omvisning-klon")).filter((ul) => /MNOK|Alle/.test(ul.textContent));
  ferdig({
    tittel: boks.querySelector("h2").textContent,
    valgte: omsetning.filter((ul) => ul.querySelector("input:checked, .valgt")).map((ul) => ul.textContent.trim()),
    alle: omsetning.filter((ul) => ul.closest(".forklaring")).map((ul) => getComputedStyle(ul).display),
    antall: kopiene.length,
  });
"""


def test_steg_27_bare_ett_valg_ser_valgt_ut(klient, tmp_path):  # noqa: F811
    """BL5 og ECH11: ville feilet hvis kopien av «Alle» tok med avkrysningen
    fra siden, så både «Over 32 MNOK» og «Alle» så valgt ut, eller hvis «Alle»
    sto som blokk midt i setningen."""
    from test_omvisningen_8_37c_nettleser_svarene import BREDDE, HOEYDE, _indeksen
    from test_omvisningen_8_37c_nettleser_svarene import _foer as foer_fra

    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    html = klient.get("/folg").data.decode("utf-8")
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, STEG_27, foer_fra("/folg", steget=_indeksen(html, 28), aksjen=aksjen))
    assert len(r["valgte"]) == 1 and r["valgte"][0].startswith("Over"), r
    assert r["alle"] == ["inline-block"], r


STEG_12 = """
  await vent(80);
  const boks = document.querySelector(".omvisning");
  ferdig({tittel: boks.querySelector("h2").textContent, merket: boks.querySelectorAll(".omvisning-rad .utenformerke").length,
          paa_siden: document.querySelectorAll("main .utenformerke").length});
"""


@pytest.mark.parametrize("under", [False, True])
def test_steg_12_raden_om_utenfor_maalingen(klient, tmp_path, monkeypatch, under):  # noqa: F811
    """TH11: raden «Utenfor målingen» i steg 12 står med en egen aksje under
    grensen, og ikke uten (AK43). Grensen settes over alle aksjene i demoen,
    så de egne aksjene står under den."""
    import valg
    from test_omvisningen_8_37c_nettleser_svarene import BREDDE, HOEYDE, _indeksen
    from test_omvisningen_8_37c_nettleser_svarene import _foer as foer_fra

    if under:
        monkeypatch.setattr(valg, "GRENSE_MNOK", 10**9)
    html = klient.get("/").data.decode("utf-8")
    aksjen = dataene(html)["aksjen"]
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, STEG_12, foer_fra("/", steget=_indeksen(html, 12), aksjen=aksjen))
    assert r["tittel"] == "Dine egne aksjer", r
    assert (r["paa_siden"] > 0) is under, r
    assert r["merket"] == (1 if under else 0), r


# Gruppens svar 10.12 kl. 00:05 på S11 (TH1): steg 10 kjørt med siste dag i dag,
# i går og for tre dager siden.
# Story 8.44 (AK39, beskjeden 12.12 kl. 14:02): steg 10 har tre rader i stedet
# for tre kort, og merket med knappen står i den første raden.
STEG_10 = """
  await vent(80);
  const boks = document.querySelector(".omvisning");
  const kort = boks.querySelector(".omvisning-rad .merket");
  ferdig({tittel: boks.querySelector("h2").textContent, merket: kort ? kort.textContent.trim() : null});
"""


@pytest.mark.parametrize("dager_etter", [0, 1, 3])
def test_s11_merket_i_steg_10_er_navnet_paa_knappen(klient, tmp_path, monkeypatch, dager_etter):  # noqa: F811
    """S11: ville feilet hvis merket i steg 10 var skrevet fast, eller ikke
    fulgte navnet den første knappen har den dagen («I dag», «I går» eller
    ukedagen, AK30)."""
    from datetime import datetime, time, timedelta, timezone

    import app as app_modul
    from demo import SLUTTDATO
    from perioder import foerste_knapp
    from test_omvisningen_8_37c_nettleser_svarene import BREDDE, HOEYDE, _indeksen
    from test_omvisningen_8_37c_nettleser_svarene import _foer as foer_fra

    idag = SLUTTDATO + timedelta(days=dager_etter)
    monkeypatch.setattr(app_modul, "naa", lambda: datetime.combine(idag, time(10, 0), tzinfo=timezone.utc))
    html = klient.get("/").data.decode("utf-8")
    aksjen = dataene(html)["aksjen"]
    r = _kjoer(html, tmp_path, BREDDE, HOEYDE, STEG_10, foer_fra("/", steget=_indeksen(html, 10), aksjen=aksjen))
    assert r["merket"] == foerste_knapp(SLUTTDATO, idag), r
