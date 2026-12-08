"""Story 9.18: rettingene før brukertest 2 (gruppens svar 17.11 kl. 13:03–13:33).

Funnene er fra den heuristiske evalueringen (docs/heuristisk-evaluering.md).
Testene i nettleseren bruker fremgangsmåten i test_hjelpefeltet.py: ingen
server og ingenting fra nettet (AD-8), og de hoppes over uten Edge eller
Chrome, unntatt i CI.
"""

import os
import re

import pytest

from test_hjelpefeltet import NETTLESER, _kjoer
from test_hjelpetekster import base, basemal, klient  # noqa: F401

# Uten Edge eller Chrome hoppes testene i nettleseren over, unntatt i CI.
I_NETTLESEREN = pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")


def _tekst(html: str) -> str:
    return " ".join(re.sub(r"<[^>]+>", " ", html).split())


@pytest.fixture
def side(klient, base):  # noqa: F811
    def hent(adresse: str) -> str:
        svar = klient.get(adresse)
        assert svar.status_code == 200, adresse
        return svar.get_data(as_text=True)

    return hent


RAD = re.compile(
    r'<td class="selskap">(.*?)</td>.*?<td class="tall styrke">(.*?)</td>\s*<td class="retning">(.*?)</td>', re.S
)


class TestTabellenPaaSmalSkjerm:
    """HE3: på smal skjerm står styrken og retningen under selskapsnavnet, så
    kjernen synes uten å dra tabellen sidelengs. Tabellen ruller fortsatt i
    sin boks (avgjørelsen 17.10 om tabellen på smal skjerm)."""

    @pytest.mark.parametrize("adresse", ["/", "/min-liste?vis=alle"])
    def test_hver_rad_har_styrken_og_retningen_under_navnet(self, side, adresse):
        """Ville feilet uten linja under navnet, eller med en annen styrke
        eller retning enn kolonnene i samme rad."""
        rader = RAD.findall(side(adresse))
        assert len(rader) > 5, adresse
        for selskap, styrke, retning in rader:
            treff = re.search(r'<span class="smal-signal" aria-hidden="true">(.*)', selskap, re.S)
            assert treff, selskap[:200]
            linja = _tekst(treff.group(1).split('<span class="hentet"')[0].split('<span class="egen-dag"')[0])
            styrken = re.match(r"\d av \d\b", _tekst(styrke))
            if styrken:
                assert linja.startswith(styrken.group(0) + " · "), (linja, _tekst(styrke))
                symbol, ord_ = re.search(r'aria-hidden="true">([^<]+)</span>\s*([^<]+)</span>', retning).groups()
                assert linja.endswith(f"{symbol.strip()} {ord_.strip()}"), (linja, _tekst(retning))
            else:
                assert _tekst(styrke).startswith(linja), (linja, _tekst(styrke))
                assert linja.startswith("– ")

    def test_linja_vises_bare_paa_smal_skjerm(self):
        """Ville feilet hvis linja sto på bred skjerm også, eller ikke ble vist
        på smal skjerm."""
        from test_utseende import STILARKET, _reglene

        reglene = _reglene(STILARKET.read_text(encoding="utf-8"))
        kropper = {(ramme, velger): kropp for ramme, velger, kropp in reglene}
        velger = ":where(.side-oversikt) td.selskap .smal-signal"
        assert "display: none" in kropper[("", velger)]
        # Story 9.19: bruddene er i bredden på boksen rundt tabellen, der
        # kolonnene slutter å få plass, ikke 760 px vindu
        # (TestBareEnGangIAlleBredder). Fra 573 px står styrken i sin kolonne,
        # så linja viser bare retningen.
        assert kropper[("", ":where(.side-oversikt) .tabellboks#aksjene")] == "container-type: inline-size"
        # Tabellen er like bred i alle visningene, så kolonnene står på samme sted.
        assert kropper[("", ":where(.side-oversikt) .tabellboks#aksjene table")] == "min-width: 709px"
        assert "display: block" in kropper[("@container (width < 709px)", velger)]
        styrken = ":where(.side-oversikt) td.selskap .smal-styrke"
        assert kropper[("@container (573px <= width < 709px)", styrken)] == "display: none"

    @pytest.mark.parametrize("bredde, synlig", [(390, True), (1280, False)])
    @I_NETTLESEREN
    def test_i_nettleseren(self, side, tmp_path, bredde, synlig):
        """Ville feilet hvis styrken og retningen lå utenfor skjermen ved
        390 px, eller linja sto under navnet ved 1280 px."""
        skript = """
          const boks = document.querySelector(".tabellboks").getBoundingClientRect();
          const linjer = Array.from(document.querySelectorAll(".tabellboks .smal-signal"));
          const synlige = linjer.filter((l) => l.getBoundingClientRect().width > 0);
          const utenfor = synlige.filter((l) => l.getBoundingClientRect().right > boks.right + 0.5);
          const styrke = document.querySelector(".tabellboks td.styrke").getBoundingClientRect();
          ferdig({linjer: linjer.length, synlige: synlige.length, utenfor: utenfor.length,
                  styrke_utenfor: styrke.left >= boks.right,
                  side_ruller: document.documentElement.scrollWidth > document.documentElement.clientWidth});
        """
        svar = _kjoer(side("/"), tmp_path, bredde, skript)
        assert svar["linjer"] > 5
        assert svar["synlige"] == (svar["linjer"] if synlig else 0)
        assert svar["utenfor"] == 0
        assert svar["side_ruller"] is False
        if synlig:
            # Kolonnen for styrken ligger fortsatt utenfor, som før: tabellen
            # ruller i sin boks.
            assert svar["styrke_utenfor"] is True


class TestBareEnGangIAlleBredder:
    """Story 9.19 (spørsmål 4 i 9.18, gruppens svar 17.11 kl. 18:23): styrken
    og retningen står hver bare én gang i alle bredder. Bruddene er i bredden
    på boksen rundt tabellen (@container), ikke vinduet, så et rullefelt ikke
    flytter dem (gjennomgangen, BH1). Målt i Edge 17.11 med demoens aksjer:
    kolonnen for signalstyrken får plass når boksen er minst 573 px, og
    kolonnen for retningen når den er minst 709 px, på oversikten, med en
    periode, med «Velg dag» og i Min liste, også med bare stjernene, fordi
    tabellen er minst 709 px (før var den 707 px der, og bruddene kom 2 px for
    tidlig). Under 573 px står styrken og retningen i linja under navnet, fra
    573 px bare retningen, og fra 709 px ingen linje. Før sto hele linja til
    og med 760 px vindu: retningen sto to ganger i 743–760 px og styrken i
    607–760 px."""

    # Gjennomgangen (ECH1): samme rad i Min liste, med en periode og med
    # «Velg dag», også en dag med signalet i ettertid (2.17).
    SIDENE = (
        "/",
        "/min-liste",
        "/min-liste?vis=alle&periode=1-uke",
        "/?periode=1-mnd",
        "/?periode=velg&dag=2026-09-18",
    )
    SKRIPT = """
      ${foer}
      const boks = document.querySelector("#aksjene");
      const innerst = boks.getBoundingClientRect().left + boks.clientLeft;
      const faarPlass = (velger) => {
        const r = document.querySelector(velger).getBoundingClientRect();
        return boks.scrollLeft === 0 && r.left >= innerst && r.right <= innerst + boks.clientWidth + 0.5;
      };
      // Teksten som synes i linja (innerText tar ikke med det som er skjult),
      // for hver rad med signal. Gjennomgangen (ECH2): ikke linja under i
      // Min liste med «Sammenlign med».
      const rader = Array.from(document.querySelectorAll("#aksjene tbody tr:not(.sammenligning)")).filter(
        (tr) => tr.querySelector("td.styrke .pille, td.styrke .styrketall"));
      const linjer = rader.map((tr) => {
        const l = tr.querySelector(".smal-signal");
        const celle = tr.querySelector("td.retning");
        const symbol = celle.querySelector(".symbol");
        const ord = celle.textContent.replace(symbol ? symbol.textContent : "", "").trim();
        const tekst = l.getBoundingClientRect().width > 0 ? l.innerText : "";
        return {styrke: /[0-9] av [0-9]/.test(tekst), retning: ord.length > 0 && tekst.includes(ord),
                merket: !!tr.querySelector("td.styrke .ettertid-merke"), ettertid: tekst.includes("i ettertid")};
      });
      // Gjennomgangen (BH4): ingen tom linje i en rad uten signal.
      const tomme = Array.from(document.querySelectorAll("#aksjene .smal-signal")).filter(
        (l) => getComputedStyle(l).display !== "none" && !l.innerText.trim()).length;
      ferdig({boksen: boks.clientWidth, rader: rader.length, linjer, tomme,
              styrkekolonnen: faarPlass("#kolonne-signal"),
              retningskolonnen: faarPlass("#kolonne-retning")});
    """

    def _sjekk(self, side, tmp_path, adresse, bredde, foer=""):
        svar = _kjoer(side(adresse), tmp_path, bredde, self.SKRIPT.replace("${foer}", foer))
        assert svar["rader"] > 3, (adresse, svar)
        assert svar["tomme"] == 0, (adresse, bredde, svar)
        for linja in svar["linjer"]:
            hvor = (adresse, bredde, svar["boksen"], linja)
            assert linja["styrke"] + svar["styrkekolonnen"] == 1, ("styrken", *hvor)
            assert linja["retning"] + svar["retningskolonnen"] == 1, ("retningen", *hvor)
            # Merket «i ettertid» står i cellen for styrken, så det følger
            # delen med styrken i linja (gjennomgangen, VG1).
            assert linja["ettertid"] == (linja["merket"] and linja["styrke"]), ("i ettertid", *hvor)
        return svar

    # Ingen bredde nærmere enn 3 px fra bruddene, fordi skriftene i CI kan gi
    # en annen bredde på tabellen. Boksen er 34 px smalere enn vinduet. Lokalt
    # 17.11 besto også 605–608 og 741–744 px i ni visninger.
    @pytest.mark.parametrize("bredde", [390, 604, 610, 640, 705, 739, 746, 760, 1280])
    @pytest.mark.parametrize("adresse", SIDENE)
    @I_NETTLESEREN
    def test_styrken_og_retningen_en_gang_hver(self, side, tmp_path, adresse, bredde):
        """Ville feilet hvis styrken eller retningen sto både i linja og i en
        kolonne som får plass i boksen (som styrken ved 640–739 px og
        retningen ved 746 og 760 px før 9.19), eller ingen av stedene, eller
        merket «i ettertid» sto uten styrken i linja."""
        self._sjekk(side, tmp_path, adresse, bredde)

    @pytest.mark.parametrize("bredde, merket", [(390, True), (640, False)])
    @I_NETTLESEREN
    def test_en_dag_i_ettertid(self, side, tmp_path, bredde, merket):
        """Gjennomgangen (VG1): fredag 18.09 er Kvitstein Mineral og de andre
        regnet i ettertid i demoen. Ved 390 px står «· i ettertid» med styrken
        i linja, og ved 640 px står bare retningen, fordi merket står i
        kolonnen for styrken. Ville feilet hvis merket fulgte retningen."""
        svar = self._sjekk(side, tmp_path, "/?periode=velg&dag=2026-09-18", bredde)
        med_merket = [l for l in svar["linjer"] if l["merket"]]
        assert len(med_merket) > 5
        assert all(l["ettertid"] is merket for l in med_merket), svar["linjer"]

    # Gjennomgangen (BH1): med et rullefelt på 17 px er boksen smalere enn
    # vinduet sier. Ved 620 px vindu er boksen da 569 px, så styrken må stå i
    # linja, og ved 756 px er den 705 px, så retningen må stå der.
    @pytest.mark.parametrize("bredde", [620, 756])
    @I_NETTLESEREN
    def test_med_rullefelt(self, side, tmp_path, bredde):
        """Ville feilet med bruddene i bredden på vinduet (@media), der et
        rullefelt gjorde boksen smalere uten å flytte bruddet."""
        foer = 'document.documentElement.style.paddingRight = "17px"; await vent(100);'
        svar = self._sjekk(side, tmp_path, "/", bredde, foer)
        assert svar["boksen"] == bredde - 34 - 17


# Story 8.37c: boksen, rullingen og stegene om notatene i den gamle omvisningen
# (HE16, HE17 og HE18) er erstattet av den nye omvisningen. De prøves i
# test_omvisningen_8_37c.py og test_omvisningen_8_37c_nettleser.py.
