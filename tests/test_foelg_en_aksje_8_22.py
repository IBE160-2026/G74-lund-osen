"""Story 8.22, del C: «Følg en aksje» med alle som kan følges - NFR-06, AD-3, AD-10.

Spesifikasjonen er spec-8-22-foelg-en-aksje-og-min-liste.md, spørsmål 4-8, og
tillegg 3 (svarene 10.11 kl. 22:44): sorteringen i stedet for de tre forslagene.
Hver test lager sin egen base under tmp_path (regel 22), og ingen test gjør
nettkall (AD-8). Omsetningene er oppdiktet, ingen tall fra kildene (regel 16).
"""

import re
from datetime import date
from pathlib import Path

import ferdige_lister
from ferdige_lister import Foelgbar, filtrer, sorter
from test_ferdige_lister import maal
from test_valg import faste_bransjer, klient, lager, med_boersen, stier  # noqa: F401  (fiksturene)

ROT = Path(__file__).resolve().parent.parent


def _side(klient, adresse="/folg"):  # noqa: F811
    return klient.get(adresse).data.decode("utf-8")


def _rader(html: str, synlige: bool = True) -> list[str]:
    """Tickerne i hele lista (id foelgbare), i rekkefølgen de står. Tillegg 3:
    radene er rader i en tabell."""
    lista = html.split('<tbody id="foelgbare">', 1)[1].split("</tbody>", 1)[0]
    ut = []
    for tr in re.findall(r"<tr class=\"foelgbar\"[^>]*>.*?</tr>", lista, re.S):
        if synlige and " hidden>" in tr.split("\n", 1)[0]:
            continue
        ut.append(re.search(r'href="/folg\?kode=([A-Z0-9]+)', tr).group(1))
    return ut


class TestLista:
    def test_alle_som_kan_foelges_med_antallet(self, klient, stier):  # noqa: F811
        """Ville feilet hvis lista bare viste søketreff, eller tok med en
        aksje uten bransje (MULTI). Tillegg 3: «Mest omsatt først» er valgt
        fra start, og de som ikke er målt, står sist etter navnet."""
        med_boersen(stier[1], [("MULTI", "Aaa Multi ASA")])
        maal(stier[1], [("NYD", 90e6), ("NYA", 10e6)])
        html = _side(klient)
        assert '<span id="antall-alle">4</span> aksjer på Oslo Børs kan følges.' in html
        assert _rader(html) == ["NYD", "NYA", "NYB", "NYC"]
        assert _rader(_side(klient, "/folg?sorter=navn")) == ["NYA", "NYB", "NYC", "NYD"]
        assert "MULTI" not in html.split("<main>", 1)[1]

    def test_en_aksje_i_lista_eller_som_venter_staar_ikke(self, klient, stier):  # noqa: F811
        """Ville feilet hvis en aksje som alt følges eller venter, kunne
        følges igjen fra lista."""
        l = lager(stier[1])
        l.folg("NYB", "Helse")
        l._t.close()
        html = _side(klient)
        assert _rader(html) == ["NYA", "NYC", "NYD"] and "EQNR" not in _rader(html)

    def test_foelg_paa_hver_rad_og_ikke_maalt_enna(self, klient, stier):  # noqa: F811
        """Spørsmål 4: ville feilet hvis en rad manglet «Følg», knappen ikke
        gikk til «Følge …?», eller en aksje uten måling ikke var merket
        «ikke målt ennå»."""
        maal(stier[1], [("NYA", 50e6), ("NYB", 10e6)])
        html = _side(klient)
        rad_c = html.split('data-kode="nyc" data-navn="ny c asa"', 1)[1].split("</tr>", 1)[0]
        assert "ikke målt ennå" in rad_c and '<a class="knapp hoved" href="/folg?kode=NYC"' in rad_c
        assert ">Følg</a>" in rad_c
        rad_a = html.split('data-kode="nya" data-navn="ny aksje asa"', 1)[1].split("</tr>", 1)[0]
        assert (
            'ca. 50,0 MNOK<span class="skjult">, </span><span class="fra">målt 22.10</span>' in rad_a
            and "Utenfor målingen" not in rad_a
        )
        rad_b = html.split('data-kode="nyb" data-navn="ny b asa"', 1)[1].split("</tr>", 1)[0]
        assert "Utenfor målingen" in rad_b and "</svg>Helse</span>" in rad_b

    def test_radene_som_tabellen_paa_oversikten(self, klient, stier):  # noqa: F811
        """Tillegg 3: ville feilet hvis radene ikke sto i samme kort med
        svart kolonnerad som tabellen på oversikten, med navnet og så
        tickeren og bransjeikonet under i første celle, omsetningen i en egen
        kolonne og «Følg» i den siste, til høyre."""
        maal(stier[1], [("NYA", 50e6)])
        html = _side(klient)
        boksen = html.split('<div class="tabellboks folgtabell" role="region" aria-label="Aksjene som kan følges"', 1)[
            1
        ]
        hode = boksen.split("<thead>", 1)[1].split("</thead>", 1)[0]
        # Story 8.42 (U142, spørsmål 14): kolonnen med «Følg» har en synlig overskrift.
        assert re.findall(r"<th[^>]*>", hode) == ["<th>", '<th class="tall">', '<th class="valg">']
        assert ">Selskap</th>" in hode and ">Omsetning<span" in hode
        # Story 8.26 (tillegg 17): raden har flere data- for skriptet etter navnet.
        rad = boksen.split('data-kode="nya" data-navn="ny aksje asa"', 1)[1].split(">", 1)[1].split("</tr>", 1)[0]
        celler = re.findall(r'<td class="([^"]+)">', rad)
        assert celler == ["selskap", "tall omsetning", "valg"]
        selskap = rad.split('<td class="selskap">', 1)[1].split("</td>", 1)[0]
        assert re.fullmatch(
            r'Ny Aksje ASA<span class="skjult">, </span><span class="linje">NYA · <svg class="bransjesymbol".*</svg>Kraft</span>',
            selskap,
            re.S,
        )
        assert ">Følg</a></td>" in rad.split('<td class="valg">', 1)[1]
        css = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
        assert ":where(.side-oversikt) .folgtabell td.valg { width: 1%; text-align: right;" in css

    def test_bytt_ut_bruker_den_samme_lista(self, klient, stier):  # noqa: F811
        """Ville feilet hvis «Bytt ut» mistet byttet i en rad eller i
        filterskjemaet (gjennomgangen, VG10)."""
        maal(stier[1], [("NYA", 50e6)])
        html = _side(klient, "/folg?bytt=DNB&bransje=Kraft")
        assert '<a class="knapp hoved" href="/folg?kode=NYA&amp;bytt=DNB" aria-label="Bytt inn Ny Aksje ASA">' in html
        skjema = html.split('<form class="folgfilter"', 1)[1].split("</form>", 1)[0]
        assert '<input type="hidden" name="bytt" value="DNB">' in skjema
        # Gjennomgangen (VG11): byttet med flere bransjer og sorteringen.
        html = _side(klient, "/folg?bytt=DNB&bransje=Kraft&bransje=Helse&sorter=navn")
        assert _rader(html) == ["NYA", "NYB", "NYC", "NYD"]
        # Story 8.42 (U142, spørsmål 14): overskriften står synlig.
        assert '<th class="valg">Bytt inn</th>' in html
        assert '<input type="radio" name="sorter" value="navn" checked>' in html

    def test_hjelpen_ved_spoersmaalstegnet(self, klient):  # noqa: F811
        """Ville feilet hvis «?» manglet, eller hjelpen ikke sa at «Mest omsatt
        først» ikke er en rangering etter kursen (tillegg 3, NFR-06)."""
        html = _side(klient)
        assert 'popovertarget="hjelp-folg"' in html and '<div id="hjelp-folg" class="hjelpevindu" popover>' in html
        # Story 8.26 (tillegg 18): teksten er kortet til «ikke etter signalet».
        assert "ikke etter signalet" in html.split('<div id="hjelp-folg"', 1)[1]


class TestFilteret:
    def test_soeket_uten_skript(self, klient):  # noqa: F811
        """Spørsmål 8: ville feilet hvis knappen «Vis» ikke filtrerte på
        serveren, så siden uten skript viste alle."""
        html = _side(klient, "/folg?q=ny+b")
        # Story 8.46 (AK7): treffene fra starten står først, også i radene som
        # er skjult, så NYB står foran de andre.
        assert _rader(html) == ["NYB"] and _rader(html, synlige=False) == ["NYB", "NYA", "NYC", "NYD"]
        # Story 8.26 (tillegg 17): antallet i filteret står i et eget felt for skriptet.
        assert '<span id="antall-vist">1</span> av <span id="antall-filtrert">4</span> vises.' in html
        assert 'id="ingen-treff" hidden' in html
        html = _side(klient, "/folg?q=zzz")
        # Story 8.38 (AK10, AK11): avsnittet har grunnene som data, og «Vis alle».
        assert _rader(html) == [] and re.search(r'id="ingen-treff" data-ingen="[^"]*"', html)

    def test_bransjen_med_symbolet(self, klient):  # noqa: F811
        """Ville feilet hvis filteret på bransje manglet, var uten symbol,
        eller et ukjent valg i adressen ga en tom liste."""
        html = _side(klient, "/folg?bransje=Helse")
        assert _rader(html) == ["NYB"]
        assert re.search(
            r'<input type="checkbox" name="bransje" value="Helse" checked> <svg class="bransjesymbol"', html
        )
        assert _rader(_side(klient, "/folg?bransje=Tull")) == ["NYA", "NYB", "NYC", "NYD"]

    def test_flere_bransjer_samtidig_og_med_omsetningen(self, klient, stier):  # noqa: F811
        """Tillegg 3: ville feilet hvis bare den siste bransjen i adressen
        gjaldt, hvis omsetningen ikke gjaldt i tillegg, eller hvis begge
        bransjene ikke var krysset av og sto i overskriften."""
        maal(stier[1], [("NYA", 50e6), ("NYB", 10e6), ("NYC", 40e6)])
        html = _side(klient, "/folg?bransje=Kraft&bransje=Helse&sorter=navn")
        assert _rader(html) == ["NYA", "NYB", "NYC", "NYD"]
        for b in ("Helse", "Kraft"):
            assert f'<input type="checkbox" name="bransje" value="{b}" checked>' in html
        assert '<h2 class="alle-tittel" id="alle-tittel">Alle som kan følges i Helse og Kraft</h2>' in html
        # Story 8.43: NYB med 10 MNOK står i «10–32 MNOK».
        assert _rader(_side(klient, "/folg?bransje=Kraft&bransje=Helse&omsetning=mellom")) == ["NYB"]
        assert _rader(_side(klient, "/folg?bransje=Helse&bransje=Tull")) == ["NYB"]

    def test_alle_tar_bort_bransjene_og_beholder_resten(self, klient):  # noqa: F811
        """Tillegg 3: ville feilet hvis «Alle» ikke var merket uten valgt
        bransje, var merket med en bransje valgt, eller mistet søket,
        omsetningen, sorteringen eller byttet."""
        html = _side(klient)
        assert '<a class="valgbrikke valgt" href="/folg#filteret" aria-current="true">Alle</a>' in html
        html = _side(klient, "/folg?q=ny&bransje=Kraft&omsetning=over&sorter=navn&bytt=DNB&bransje=Helse")
        assert (
            '<a class="valgbrikke" href="/folg?q=ny&amp;omsetning=over&amp;sorter=navn&amp;bytt=DNB#filteret">Alle</a>'
            in html
        )

    def test_det_valgte_er_oransje_med_et_merke(self):
        """Tillegg 3: ville feilet hvis det valgte ikke var oransje som
        bryterne i Innstillinger, var gult («skilte seg ut»), eller bare
        hadde fargen, uten hakemerket."""
        css = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
        valgt = ":where(.side-oversikt) .valgbrikke:has(input:checked), :where(.side-oversikt) .valgbrikke.valgt {"
        regel = css.split(valgt, 1)[1].split("}", 1)[0]
        assert "background: var(--oransje)" in regel and "gul" not in regel
        assert '.innstillingsbryter[aria-checked="true"] .spor { background: var(--oransje); }' in css
        assert "color: var(--blekk)" in regel
        # Gjennomgangen (VG1): hakemerket gjelder også de avkryssede, ikke bare «Alle».
        hele = ":where(.side-oversikt) .valgbrikke:has(input:checked)::before, :where(.side-oversikt) .valgbrikke.valgt::before {"
        merke = css.split(hele, 1)[1].split("}", 1)[0]
        assert 'content: "✓"' in merke
        # VG2: boksen er usynlig, men kan nås med tastaturet, og fokus står rundt brikken.
        boksen = css.split(":where(.side-oversikt) .valgbrikke input {", 1)[1].split("}", 1)[0]
        assert "opacity: 0" in boksen and "display: none" not in boksen and "visibility" not in boksen
        fokus = css.split(":where(.side-oversikt) .valgbrikke:has(input:focus-visible),", 1)[1].split("}", 1)[0]
        assert "outline: 3px solid var(--blekk)" in fokus
        # VG10, VG12: tabellen får plass ved 390 px, og det valgte synes i høykontrast.
        assert ":where(.side-oversikt) .folgtabell table { min-width: 0; }" in css
        assert re.search(
            r"@media \(forced-colors: active\) \{\s*:where\(\.side-oversikt\) \.valgbrikke:has\(input:checked\)[^}]*Highlight",
            css,
        )

    def test_maalt_omsetning(self, klient, stier):  # noqa: F811
        """Spørsmål 6: ville feilet hvis «Over 32 MNOK», «10–32 MNOK», «Under 10
        MNOK» eller «Ikke målt ennå» viste feil aksjer (story 8.43). NYC er målt med feil, og regnes
        som ikke målt, som i Valglager.omsetning."""
        maal(stier[1], [("NYA", 50e6), ("NYB", 10e6), ("NYC", None)])
        assert _rader(_side(klient, "/folg?omsetning=over")) == ["NYA"]
        # Story 8.43: NYB med 10 MNOK står i «10–32 MNOK», og ingen er under 10 MNOK.
        assert _rader(_side(klient, "/folg?omsetning=mellom")) == ["NYB"]
        assert _rader(_side(klient, "/folg?omsetning=lav")) == []
        assert _rader(_side(klient, "/folg?omsetning=ikke")) == ["NYC", "NYD"]


class TestSorteringen:
    """Tillegg 3 (svarene 10.11 kl. 22:44): kortet «Mest omsatt» er borte, og
    lista sorteres «Mest omsatt først», «A–Å» eller «Bransje»."""

    def test_de_tre_sorteringene(self, klient, stier):  # noqa: F811
        """Ville feilet hvis «Mest omsatt først» var ordnet etter noe annet
        enn omsetningen, eller satte en som ikke er målt, foran en målt, eller
        hvis «A–Å» eller «Bransje» ga en annen rekkefølge. Bransjene står i
        samme rekkefølge som filteret (Helse foran Kraft)."""
        maal(stier[1], [("NYA", 20e6), ("NYC", 80e6), ("NYB", 50e6)])
        assert _rader(_side(klient)) == ["NYC", "NYB", "NYA", "NYD"]
        assert _rader(_side(klient, "/folg?sorter=omsatt")) == ["NYC", "NYB", "NYA", "NYD"]
        assert _rader(_side(klient, "/folg?sorter=navn")) == ["NYA", "NYB", "NYC", "NYD"]
        assert _rader(_side(klient, "/folg?sorter=bransje")) == ["NYB", "NYA", "NYC", "NYD"]
        assert _rader(_side(klient, "/folg?sorter=tull")) == ["NYC", "NYB", "NYA", "NYD"]

    def test_valget_staar_i_skjemaet_med_filteret(self, klient):  # noqa: F811
        """Ville feilet hvis sorteringen ikke sto som brikker i samme skjema
        som filteret, så et filter mistet sorteringen, eller den valgte ikke
        var merket."""
        html = _side(klient, "/folg?sorter=bransje&bransje=Kraft")
        skjema = html.split('<form class="folgfilter"', 1)[1].split("</form>", 1)[0]
        sortering = skjema.split('<fieldset class="sorteringen">', 1)[1].split("</fieldset>", 1)[0]
        assert "<legend>Sorter</legend>" in sortering
        assert '<input type="radio" name="sorter" value="bransje" checked> Bransje</label>' in sortering
        assert '<input type="radio" name="sorter" value="omsatt"> Mest omsatt først</label>' in sortering
        assert '<input type="radio" name="sorter" value="navn"> A–Å</label>' in sortering

    def test_kortet_er_borte_og_ingen_rangering(self, klient, stier):  # noqa: F811
        """NFR-06: ville feilet hvis kortet «Mest omsatt» eller «høyst tre»
        sto igjen, hvis linja om at omsetningen ikke er kursen manglet ved
        «Mest omsatt først» eller sto ved en annen sortering, eller hvis siden
        brukte ord som «ukens beste» eller «anbefal»."""
        maal(stier[1], [("NYA", 50e6)])
        html = _side(klient)
        assert 'class="forslagene"' not in html and "høyst tre" not in html
        # Gjennomgangen 11.12 av 8.42 (T5, spørsmål 42): «vanlig», ikke «median».
        linja = "Ordnet etter vanlig omsetning de 3 siste månedene, ikke etter kursen eller signalet."
        assert linja in html.split('<p class="antall-vist">', 1)[1].split("</p>", 1)[0]
        # Story 8.26 (tillegg 17): linja står skjult, så skriptet kan vise den ved «Mest omsatt først».
        assert f'<span id="ordnet-etter" hidden> {linja}</span>' in _side(klient, "/folg?sorter=navn")
        for ord_ in ("ukens beste", "anbefal", "beste aksje", "vinner"):
            assert ord_ not in html.lower()


class TestFunksjonene:
    A = Foelgbar("AA", "Alfa", "Kraft", 50e6, date(2026, 10, 22), False)
    B = Foelgbar("BB", "Beta", "Kraft", 10e6, date(2026, 10, 22), False)
    C = Foelgbar("CC", "Cæsar", "Helse", None, None, False)

    def test_filtrer(self):
        """Ville feilet hvis søket skilte på store og små bokstaver, eller
        filtrene ga noe annet enn de fire valgene sier."""
        rader = [self.A, self.B, self.C]
        assert filtrer(rader, "CÆS", (), "") == [self.C]
        assert filtrer(rader, "", ("Kraft",), "mellom") == [self.B]
        assert filtrer(rader, "", (), "ikke") == [self.C]
        assert filtrer(rader, " ", (), "") == rader
        # Gjennomgangen (BH5, ECH7): ticker og navn hver for seg, som skriptet.
        assert filtrer(rader, "a al", (), "") == []
        # Tillegg 3: flere bransjer samtidig, og omsetningen i tillegg.
        assert filtrer(rader, "", ("Kraft", "Helse"), "") == rader
        assert filtrer(rader, "", ("Helse", "Kraft"), "over") == [self.A]

    def test_grensen_er_32_mnok_som_merket(self):
        """Gjennomgangen (BH6, VG7): ville feilet hvis en aksje på nøyaktig 32
        MNOK sto under «Over» med merket, eller filteret og merket regnet
        grensen ulikt."""
        paa = Foelgbar("PP", "På grensen", "Kraft", 32e6, date(2026, 10, 22), False)
        under = Foelgbar("UU", "Under", "Kraft", 32e6 - 1, date(2026, 10, 22), False)
        assert filtrer([paa, under], "", (), "over") == [paa] and not paa.utenfor
        assert filtrer([paa, under], "", (), "mellom") == [under] and under.utenfor

    def test_norsk_alfabet(self):
        """Gjennomgangen (ECH8): ville feilet hvis Å sto foran Æ og Ø, eller
        Æ, Ø og Å foran Z."""
        from ferdige_lister import _norsk

        assert sorted(["Å", "Ø", "Z", "Æ", "A"], key=_norsk) == ["A", "Z", "Æ", "Ø", "Å"]

    def test_sorter(self):
        """Tillegg 3: ville feilet hvis en som ikke er målt, sto foran en
        målt i «Mest omsatt først», eller hvis like omsetninger ikke ble
        ordnet etter navnet."""
        lik = Foelgbar("DD", "Delta", "Kraft", 50e6, date(2026, 10, 22), False)
        assert sorter([self.C, self.B, lik, self.A], "omsatt") == [self.A, lik, self.B, self.C]
        assert sorter([self.C, self.B, self.A], "navn") == [self.A, self.B, self.C]
        assert sorter([self.A, self.B, self.C], "bransje") == [self.C, self.A, self.B]


def test_hjelpen_sier_sorteringen_og_er_du_sikker():
    """Gjennomgangen av tillegg 3 (VG6, VG8): ville feilet hvis docs/hjelp.md
    sa «høyst tre» eller «ordnet etter navnet» igjen, ikke sa at «Mest omsatt
    først» ikke er en rangering etter kursen, ikke sa hvordan bransjene krysses
    av med tastaturet, eller ikke nevnte «Er du sikker?»."""
    hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
    foelg = hjelp.split("### Hvordan følger jeg andre aksjer?", 1)[1].split("\n### ", 1)[0]
    for ord_ in (
        "«Mest omsatt først»",
        "«A–Å»",
        "«Bransje»",
        "ingen rangering etter kursen eller signalet",
        "mellomrom",
    ):
        assert ord_ in foelg, ord_
    assert "høyst tre" not in foelg and "ordnet etter navnet" not in foelg
    # Story 8.26: filteret er tatt bort, så overskriften er bare de ferdige listene.
    ferdige = hjelp.split("### Hva er de ferdige listene?", 1)[1].split("\n### ", 1)[0]
    assert "«Er du sikker?»" in ferdige and "én knapp per bransje" in ferdige


def test_skriptet_filtrerer_paa_det_samme_som_serveren():
    """Spørsmål 8: ville feilet hvis skriptet lette i noe annet enn data-kode
    og data-navn hver for seg (små bokstaver, som serveren lager), ikke
    filtrerte mens man skriver, ikke skjulte radene, eller sendte skjemaet
    ved et piltrykk (gjennomgangen, BH4, ECH2, VG1). Det kjøres ikke i en
    nettleser i testene; bildene er tatt med skriptet i Edge."""
    js = (ROT / "src" / "static" / "hjelp.js").read_text(encoding="utf-8")
    # Story 8.42 (AK6): datofeltet sender skjemaet ved et valg i kalenderen,
    # i en egen del nederst i hjelp.js, så den tas ikke med her.
    del_ = js.split("Story 8.22", 1)[1].split("Story 8.42", 1)[0]
    assert 'querySelector("input[data-folgsok]")' in del_
    # Story 8.26 (tillegg 17): søket, brikkene og sorteringen virker med en gang
    # i FOLGLISTA, uten å sende skjemaet; «Vis» står bare uten skriptet.
    assert "!rad.kode.includes(t) && !rad.navn.includes(t)" in js
    assert 'lista.querySelectorAll("tr[data-kode]")' in del_
    assert 'felt.addEventListener("input", oppdater)' in del_ and "rad.hidden = !med" in del_
    assert "toLowerCase()" in js and 'getElementById("antall-vist")' in del_
    assert "form.submit()" not in del_ and "requestSubmit" not in del_
    mal = (ROT / "src" / "templates" / "folg.html").read_text(encoding="utf-8")
    assert 'data-kode="{{ a.kode|lower }}" data-navn="{{ a.navn|lower }}"' in mal and "data-folgsok" in mal


class TestDemoen:
    """Tillegget 10.11 kl. 17:16 (svaret kl. 15:57): alt nytt kan ses i
    demoen uten nøkkel, bare med oppdiktede selskaper merket «Eksempeltall»."""

    @staticmethod
    def _klient(tmp_path, monkeypatch):
        import shutil
        from datetime import datetime

        import app as app_modul
        import demo
        from lagring_sqlite import demo_sti

        mal = tmp_path / "demo.db"
        demo.lag_demobase(mal, skriv=lambda _: None)
        sti = demo_sti()
        sti.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(mal, sti)
        monkeypatch.setenv(app_modul.I_DEMO, "1")
        monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0).astimezone())
        return app_modul.app.test_client()

    @staticmethod
    def _gjoer_plass(k):
        """Story 8.35: demoen starter med 18 aksjer, som er taket, og «Følg
        en aksje» har da «Lista er full» ved radene der «Følg» sto (gruppens
        svar 07.12 kl. 20:55 og 21:00). Brukeren fjerner først en
        av de egne, her Havrand Shipping. Den står i lista til en henting, og
        demoen henter ikke, så ni av de tolv på «Demo Børs» kan følges."""
        import valg

        assert valg.FULL in _side(k)
        svar = k.post("/fjern", data={"symbol": "HAVR", "tilbake": "oversikten"})
        assert svar.status_code == 303 and "feil=" not in svar.headers["Location"]

    def test_lista_filtrene_og_sorteringen_i_demoen(self, tmp_path, monkeypatch):
        """Ville feilet hvis demoen hadde for få oppdiktede selskaper til at
        antallet, filtrene, sorteringen og «ikke målt ennå» kunne ses, eller
        siden manglet merket «Eksempeltall»."""
        import demo

        k = self._klient(tmp_path, monkeypatch)
        self._gjoer_plass(k)
        html = _side(k)
        alle = _rader(html)
        # Story 8.35: de tolv uten de tre egne, som alt følges.
        assert len(demo.DEMOBOERSEN) == 12 and len(alle) == 12 - len(demo.EGNE_I_DEMOEN) == 9
        assert f'<span id="antall-alle">{len(alle)}</span> aksjer på Demo Børs kan følges.' in html
        # Story 8.38 (AK16): «Demoversjon: oppdiktede selskaper og kurser.»
        assert 'class="eksempeltall"' in html and "Demoversjon: oppdiktede selskaper" in html
        assert "ikke målt ennå" in html
        kraft = _side(k, "/folg?bransje=Kraft")
        # Story 8.35: Havlys Kraft og Breivik Kraft følges alt (før sto de først her).
        assert _rader(kraft) == ["STRM", "LYSV"]
        assert _rader(_side(k, "/folg?bransje=Kraft&sorter=navn")) == ["LYSV", "STRM"]
        assert _rader(_side(k, "/folg?omsetning=mellom")) == ["STRM", "NRDE"]
        # Story 8.43 (spørsmål 7): Vikvåg Forbruk har en oppdiktet måling på 4,0 MNOK.
        assert _rader(_side(k, "/folg?omsetning=lav")) == ["VKVF"]
        assert set(_rader(_side(k, "/folg?omsetning=ikke"))) == {"LYSV", "SKRH", "TNDT"}
        assert _rader(_side(k, "/folg?q=fjord")) == ["FJHE"]

    def test_brikkene_og_det_valgte_i_demoen(self, tmp_path, monkeypatch):
        """Gjennomgangen (VG3): ville feilet hvis sorteringen, avkrysningen
        for flere bransjer, «Alle» eller linja om omsetningen ikke sto i
        demoen, eller «Bransje» ga en annen rekkefølge der."""
        k = self._klient(tmp_path, monkeypatch)
        self._gjoer_plass(k)
        html = _side(k, "/folg?bransje=Kraft&bransje=Helse")
        for verdi in ("omsatt", "navn", "bransje"):
            assert f'name="sorter" value="{verdi}"' in html
        assert '<input type="radio" name="sorter" value="omsatt" checked>' in html
        for b in ("Helse", "Kraft"):
            assert f'<input type="checkbox" name="bransje" value="{b}" checked>' in html
        assert '<a class="valgbrikke" href="/folg#filteret">Alle</a>' in html
        assert "Ordnet etter vanlig omsetning de 3 siste månedene, ikke etter kursen eller signalet." in html
        assert _rader(_side(k, "/folg?bransje=Kraft&bransje=Helse&sorter=bransje")) == [
            "FJHE",
            "SKRH",
            "LYSV",
            "STRM",
        ]

    def test_de_ferdige_listene_og_er_du_sikker_i_demoen(self, tmp_path, monkeypatch):
        """Gjennomgangen (VG4): ville feilet hvis demoen ikke hadde én knapp
        med ikon og antall for hver av bransjelistene (som hjelpen sier),
        eller siden «Er du sikker?» manglet aksjene, «Avbryt», «Bruk denne
        lista» eller demoboksen. Story 8.35: tolv, fordi Matfjord Merkevarer
        har kurser og Konsum dermed en liste. Var elleve. Story 8.43 (spørsmål
        7): 13, fordi Vikvåg Forbruk er målt og Forbruk dermed har en liste."""
        k = self._klient(tmp_path, monkeypatch)
        min_liste = _side(k, "/min-liste")
        knappene = re.findall(
            r'<a class="knapp ferdigknapp" href="(/ferdig-liste\?bransje=[^"]+)"><svg class="bransjesymbol".*?<span class="antall">\d+</span>',
            min_liste,
            re.S,
        )
        assert len(knappene) == 13
        assert "ferdige lister for alle de 13 bransjene" in (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        html = _side(k, "/ferdig-liste?bransje=Kraft")
        assert "Er du sikker?" in html and "Havlys Kraft" in html
        assert '<a class="knapp" href="/min-liste#ferdige-lister">Avbryt</a>' in html
        # Story 8.42 (U144, spørsmål 13, gruppens svar 10.12 kl. 20:05): knappen heter «Bytt hele lista».
        assert "Bytt hele lista</button>" in html
        assert "Demoen henter ingenting, så lista står som «Venter på henting»." in html

    def test_bare_oppdiktede_selskaper_i_demoen(self, tmp_path, monkeypatch):
        """Ville feilet hvis en ekte ticker fra BRANSJE, eller navnet på en av
        de 15 ekte aksjene, sto i «Følg en aksje», de ferdige
        listene eller «Dine egne aksjer» i demoen (gjennomgangen, VG3)."""
        import demo
        from kursdata import AKSJEUNIVERS

        oppdiktet = {s for s, _ in demo.DEMOBOERSEN} | {a.symbol for a in demo.DEMOUNIVERS}
        ekte = set(ferdige_lister.BRANSJE) - oppdiktet
        k = self._klient(tmp_path, monkeypatch)
        self._gjoer_plass(k)
        # Story 8.35: Havlys Kraft følges alt, så bekreftelsen er for Strømsvik Kraft.
        sidene = ("/folg", "/folg?bransje=Kraft", "/folg?omsetning=ikke", "/folg?kode=STRM", "/min-liste", "/")
        # Gjennomgangen av tillegg 3 (VG5): aksjene i de ferdige listene står på siden «Er du sikker?».
        sidene += tuple(re.findall(r'href="(/ferdig-liste\?bransje=[^"]+)"', _side(k, "/min-liste")))
        assert len(sidene) == 6 + 13
        for adresse in sidene:
            html = k.get(adresse).data.decode("utf-8").split("<main>", 1)[1]
            for aksje in AKSJEUNIVERS:
                assert aksje.navn not in html, (adresse, aksje.symbol)
            # Bekreftelsen har koden i det skjulte feltet, ikke i en lenke.
            koder = (
                set(re.findall(r"kode=([A-Z0-9]+)", html))
                | set(re.findall(r'<span class="linje">([A-Z0-9]+)', html))
                | set(re.findall(r'name="kode" value="([A-Z0-9]+)"', html))
            )
            assert koder and koder <= oppdiktet and not koder & ekte, adresse
            if "kode=" in adresse:
                assert "Aksje på Demo Børs · STRM · " in html and "Oslo Børs" not in html, adresse
