"""Story 8.38: utseendet, målt i nettleseren (AK2–AK4, AK16, AK18, AK21).

Sidene lages av Flasks testklient, i demoen og fra en testbase uten
demomerket under tmp_path (regel 22), og Edge eller Chrome uten hode åpner
dem som filer, som i test_hjelpefeltet.py. Ingen server, ingen port og
ingenting fra nettet (AD-8). Testene er skrevet før rettingen og feilet mot
koden fra før.
"""

import shutil
from datetime import datetime, timezone

import pytest

import app as app_modul
import demo
from lagring_sqlite import demo_sti
from test_hjelpefeltet import NETTLESER, _kjoer, pytestmark  # noqa: F401
from test_hjelpetekster import base, basemal, klient  # noqa: F401


@pytest.fixture(scope="module")
def demomal_838(tmp_path_factory):
    sti = tmp_path_factory.mktemp("demo838") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    return sti


@pytest.fixture
def demoen(demomal_838, monkeypatch):
    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(demomal_838, sti)
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc))
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _sider(k, *adresser):
    return {a: k.get(a).data.decode("utf-8") for a in adresser}


NAVNENE_I_KOLONNERADEN = """
  const ut = {tabeller: []};
  for (const rad of document.querySelectorAll("table thead tr")) {
    const topper = [];
    for (const th of rad.querySelectorAll("th")) {
      const gaa = document.createTreeWalker(th, NodeFilter.SHOW_TEXT);
      for (let n = gaa.nextNode(); n; n = gaa.nextNode()) {
        if (!n.data.trim() || n.parentElement.closest(".under, .skjult, button")) continue;
        const r = document.createRange(); r.selectNodeContents(n);
        const b = r.getClientRects()[0];
        if (b && b.width > 1) { topper.push(Math.round(b.top * 10) / 10); break; }
      }
    }
    if (topper.length > 1) ut.tabeller.push(topper);
  }
  ferdig(ut);
"""


class TestUtseendet:
    @pytest.mark.parametrize("adresse", ["/", "/min-liste?vis=alle", "/boersometer", "/folg"])
    def test_navnene_paa_samme_hoeyde(self, demoen, tmp_path, adresse):
        """Ville feilet med en overskrift med en linje under som står 7–8 px
        lavere enn naboen, som målt 07.12 (AK2)."""
        r = _kjoer(_sider(demoen, adresse)[adresse], tmp_path, 1280, NAVNENE_I_KOLONNERADEN)
        assert r["tabeller"], adresse
        for topper in r["tabeller"]:
            assert max(topper) - min(topper) <= 1, (adresse, topper)

    def test_stegkortene(self, klient, base, tmp_path):  # noqa: F811
        """Ville feilet hvis teksten i kort 3 startet høyere enn i kort 1 og
        2 ved 1280 px (AK3)."""
        side = _sider(klient, "/min-liste")["/min-liste"]
        if 'class="kort-steg"' not in side:
            pytest.skip("Min liste har ikke stegkortene i denne basen")
        r = _kjoer(
            side,
            tmp_path,
            1280,
            """
          const topper = Array.from(document.querySelectorAll(".stegkort > .kort-steg")).map((k) => {
            const p = k.querySelector(".steg-topp + p");
            return p ? Math.round(p.getBoundingClientRect().top) : null;
          });
          ferdig({topper});
        """,
        )
        topper = [t for t in r["topper"] if t is not None]
        assert len(topper) >= 3 and max(topper) - min(topper) <= 1, topper

    def test_overskriftene_i_boersometer(self, demoen, tmp_path):
        """Ville feilet med ulik font-family eller font-size på «Mål mot
        børsen» og «Slik leser du børsometeret» (AK4)."""
        r = _kjoer(
            _sider(demoen, "/boersometer")["/boersometer"],
            tmp_path,
            1280,
            """
          const stil = (v) => { const s = getComputedStyle(document.querySelector(v)); return [s.fontFamily, s.fontSize, s.textTransform]; };
          ferdig({maal: stil("section.maal h2"), leser: stil("section.slik-leser h2")});
        """,
        )
        assert r["maal"] == r["leser"]

    def test_demostripa_paa_en_linje(self, demoen, tmp_path):
        """Ville feilet med stripa på to linjer ved 1280 px (AK16)."""
        r = _kjoer(
            _sider(demoen, "/")["/"],
            tmp_path,
            1280,
            """
          const p = document.querySelector("header.stripe .eksempeltall");
          const s = getComputedStyle(p);
          ferdig({hoeyde: p.getBoundingClientRect().height, linje: parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.5,
                  topp: parseFloat(s.paddingTop) + parseFloat(s.paddingBottom)});
        """,
        )
        assert r["hoeyde"] - r["topp"] < 1.6 * r["linje"], r

    @pytest.mark.parametrize("bredde", [1280, 390])
    def test_spoersmaalstegnene(self, demoen, tmp_path, bredde):
        """Ville feilet med et «?» på 44 px, eller uten ring (AK18)."""
        r = _kjoer(
            _sider(demoen, "/")["/"],
            tmp_path,
            bredde,
            """
          const ut = [];
          for (const k of document.querySelectorAll("button.hjelpeknapp")) {
            if (!k.getClientRects().length) continue;
            const b = k.getBoundingClientRect(); const s = getComputedStyle(k);
            ut.push([Math.round(b.width), Math.round(b.height), s.borderTopWidth, s.borderTopStyle]);
          }
          ferdig({ut});
        """,
        )
        assert r["ut"]
        for bredde_, hoeyde, kant, stil in r["ut"]:
            assert (bredde_, hoeyde) == (28, 28) and kant == "2px" and stil == "solid"

    @pytest.mark.parametrize("bredde", [1280, 390])
    def test_merket_i_ruta(self, demoen, tmp_path, bredde):
        """Ville feilet hvis «Utenfor målingen» lå over endringen i en rute
        (AK21). Rektanglene måles for hver rute med merket."""
        r = _kjoer(
            _sider(demoen, "/boersometer")["/boersometer"],
            tmp_path,
            bredde,
            """
          // Demoen har ingen aksje under grensen i rutene, så merket settes inn
          // i hver rute slik malen setter det, foran teksten for skjermleseren.
          for (const r of document.querySelectorAll(".kart a.rute")) {
            if (r.querySelector(".utenformerke")) continue;
            const m = document.createElement("span");
            m.className = "utenformerke"; m.title = "Utenfor målingen"; m.textContent = "Utenfor målingen";
            const skjult = r.querySelectorAll(":scope > .skjult");
            r.insertBefore(m, skjult.length ? skjult[skjult.length - 1] : null);
          }
          await vent(50);
          const over = [];
          let antall = 0;
          for (const m of document.querySelectorAll(".rute > .utenformerke")) {
            antall += 1;
            const e = m.parentElement.querySelector(".endring");
            const a = m.getBoundingClientRect(), b = e.getBoundingClientRect();
            const synlig = a.width > 1 && a.height > 1;
            if (synlig && b.width > 1 && a.left < b.right && a.right > b.left && a.top < b.bottom && a.bottom > b.top) over.push(m.parentElement.title);
          }
          ferdig({antall, over});
        """,
        )
        assert r["antall"] > 0
        assert r["over"] == []
