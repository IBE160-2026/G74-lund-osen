"""Story 8.42, del D: ordlista (spec-8-42-dag-for-dag-og-ordlista.md, AK13–AK17,
gruppens svar 10.12 kl. 20:05).

Ordene ordlista har valgt bort, leses fra kolonnen «Ikke bruk» i
docs/ordlista.md, så et nytt ord der gir en ny sjekk. Sidene leses i demoen og
i en testbase med demoens kurser uten demomerket (tmp_path, regel 22). Ingen
nettkall (AD-8).
"""

import re
from pathlib import Path

import pytest

import hjelpetekster as hjelpetekster_modul
import valg
from hjelpetekster import DEMO_FOR_HAAND, hjelpetekster
from test_hjelpetekster import synlig_tekst
from test_omvisningen_8_37c import _klient, dataene, demomal, ekte, ektemal, klient, tekst  # noqa: F401

ROT = Path(__file__).resolve().parents[1]
ORDLISTA = ROT / "docs" / "ordlista.md"
HJELP = ROT / "docs" / "hjelp.md"
MALENE = ROT / "src" / "templates"

# Sidene omvisningen står på, og sidene vakten leser.
SIDENE = (
    "/",
    "/min-liste?vis=alle",
    "/min-liste?vis=alle&periode=1-uke",
    "/boersometer",
    "/aksje/BRFE",
    "/aksje/BRFE?periode=velg&dag=2026-03-02",
    "/aksje/VRDS",
    "/folg",
    "/innstillinger",
    "/investorside/BRFE",
    "/ferdig-liste?liste=mest-omsatte",
)

# docs/hjelp.md: tallene for det vanlige står der (spørsmål 19), og avsnittet
# om KI-formen står (O44). Se «Unntakene» i ordlista.
# Gjennomgangen 11.12 (T5, spørsmål 42, svaret 12.12 kl. 00:45): bare i
# avsnittet ordlista nevner, ikke i hele fila, og «median» er med, fordi
# ordlista har valgt den bort.
LOV_I_HJELPEN = {"standardavvik", "median", "medianen", "medianvolumet"}
AVSNITTET_MED_TALLENE = "### Hva er båndet og søylene i kursgrafen?"
KI_FORMEN = "positivt, negativt, blandet og uten retning"

# Spørsmål 25 (gruppens svar 11.12 kl. 11:20): «rett etter ordlista», så
# omvisningen og «Følg en aksje» har ikke lenger unntak. Her sto
# VENTER_PAA_SVAR med «hver sin vei» og «signalet er målt på».
# KI-formen for de siste 20 børsdagene sier «uten retning» (O42 i avvikslista,
# bare ført opp, fordi KI-formene står, AK18). Den står på aksjesiden.
KI_FORMENS_ORD = {"uten retning"}
# Gjennomgangen 11.12 (T5): unntaket gjelder bare KI-oppsettet
# (_ki_oppsett.html), som tas ut av siden før sjekken, ikke hele siden.
KI_OPPSETTET = re.compile(r'<div class="ki-oppsett">.*?<!-- /ki-oppsett -->', re.DOTALL)

# Gjennomgangen 11.12 (T5): et ord med «om …» etter seg sjekkes i setningen
# det står i. Nøkkelen er teksten etter «om» i ordlista, og verdien det som
# gjør setningen til den sammenhengen. Et nytt «om …» i ordlista uten en
# linje her får test_hvert_om_har_en_regel til å feile.
OM_REGLENE = {
    "retningen": r"retning|\bpek",
    "3 av 3": r"3 av 3|alle tre|alle sjekkene",
    "noe annet enn knappen": r".",
    # Story 8.43 (spørsmål 16): ordene om nivåene i filteret sjekkes i setninger
    # om omsetningen i MNOK eller om nivåene, fordi «høy», «lav» og «sikker»
    # står om andre ting i docs/hjelp.md og på sidene («Er du sikker?»).
    "nivåene": r"MNOK|nivå",
    # Story 8.44 (AK18): «siste børsdag» sjekkes i setninger om rammen, ringen
    # eller streken, som vakta i test_en_dag_8_44.py, uten unntak (gruppens
    # svar 13.12 kl. 11:30).
    "rammen, ringen eller streken": r"\b(?:ramm\w*|ring\w*|strek\w*)\b",
}
# Story 8.44 (AK18, gruppens svar 13.12): en setning slutter også der
# punktumet står rett før en tagg, som «siste børsdag.</p>», så to avsnitt i
# en mal ikke leses som én setning.
SETNINGSSLUTT = re.compile(r"(?<=[.!?])(?:\s+|(?=<))")
# Knappen «I går» (perioder.foerste_knapp) og navnet på den i «…».
KNAPPEN = re.compile(r"«I går»|>\s*I går\s*<")
# Spørsmål 26 (gruppens svar 11.12 kl. 11:20): teksten i kortene for sjekkene
# (FR-706) går ikke inn i KI-grunnlaget eller kontrollen, så den er rettet
# etter ordlista, og kortene har ikke lenger unntak. Her sto SJEKKORTENE.


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


def ikke_bruk() -> list[str]:
    """Ordene i kolonnen «Ikke bruk», uten dem som har «om …» etter seg."""
    ordene = []
    for linje in ORDLISTA.read_text(encoding="utf-8").splitlines():
        celler = [c.strip() for c in linje.strip().strip("|").split("|")]
        if len(celler) != 4 or celler[0] in ("Ordet", "---"):
            continue
        for treff in re.finditer(r"«([^»]+)»(\s+om\b)?", celler[3]):
            if not treff.group(2):
                ordene.append(treff.group(1))
    return ordene


def _moenster(ord_: str) -> re.Pattern:
    """Et ord som begynner der, også bøyd («Klikk», «Klikker»), og flere ord
    som står hele («Velg dag», ikke «velg dagen»)."""
    slutt = r"(?!\w)" if " " in ord_ else ""
    return re.compile(r"(?<![\w-])" + re.escape(ord_) + slutt, re.IGNORECASE)


def om_ordene() -> list[tuple[str, str]]:
    """Gjennomgangen 11.12 (T5): ordene i «Ikke bruk» med «om …» etter seg,
    med teksten etter «om» fram til neste «, «» eller slutten. Story 8.44:
    ikke fram til neste komma, fordi «om rammen, ringen eller streken» har
    komma."""
    ordene = []
    for linje in ORDLISTA.read_text(encoding="utf-8").splitlines():
        celler = [c.strip() for c in linje.strip().strip("|").split("|")]
        if len(celler) != 4 or celler[0] in ("Ordet", "---"):
            continue
        for treff in re.finditer(r"«([^»]+)»\s+om\s+([^«]+?)\s*(?=,\s*«|$)", celler[3]):
            ordene.append((treff.group(1), treff.group(2)))
    return ordene


def _om_funn(tekst_: str) -> list[tuple[str, str]]:
    """Setningene der et ord med «om …» står i den sammenhengen ordlista
    har valgt bort, som «Alle pekte opp, så retningen er …»."""
    tekst_ = KNAPPEN.sub(" ", tekst_)
    funn = []
    for setning in SETNINGSSLUTT.split(re.sub(r"\s+", " ", tekst_)):
        for ord_, om in om_ordene():
            if re.search(r"(?<![\w-])" + re.escape(ord_) + r"(?!\w)", setning, re.IGNORECASE) and re.search(
                OM_REGLENE[om], setning, re.IGNORECASE
            ):
                funn.append((ord_, setning[:120]))
    return funn


def _funn(tekst_: str, unntak: set[str] = frozenset()) -> list:
    return [o for o in ikke_bruk() if o.lower() not in unntak and _moenster(o).search(tekst_)] + _om_funn(tekst_)


def _teksten_i(uttrykk: str) -> list[str]:
    """Gjennomgangen 11.12 (T5): tekstene i anførselstegn i et {{ … }} i en
    mal, uten navnene i koden."""
    tekstene = [a or b for a, b in re.findall(r"'([^']*)'|\"([^\"]*)\"", uttrykk)]
    return [t for t in tekstene if re.search(r"[^a-z0-9_-]", t)]


def _side(klient, adresse: str) -> str:  # noqa: F811
    svar = klient.get(adresse)
    assert svar.status_code == 200, adresse
    return svar.get_data(as_text=True)


class TestAK13Ordlista:
    def test_fila_har_frontmatter_som_prd(self):
        """Spørsmål 1: ville feilet uten docs/ordlista.md, eller uten title,
        status aktiv, created og updated."""
        hode = ORDLISTA.read_text(encoding="utf-8").split("---")[1]
        assert re.search(r'^title: "Ordlista"$', hode, re.M)
        assert re.search(r"^status: aktiv$", hode, re.M)
        assert re.search(r"^created: \d{4}-\d{2}-\d{2}$", hode, re.M)
        assert re.search(r"^updated: \d{4}-\d{2}-\d{2}T\d{2}:\d{2}$", hode, re.M)

    def test_ordene_fra_del_2(self):
        """Ville feilet hvis et ord fra del 2 manglet, eller lista ikke hadde
        ord å sjekke."""
        tekst_ = ORDLISTA.read_text(encoding="utf-8")
        for ord_ in ("Trend (T)", "Bevegelse (B)", "Interesse (I)", "Positiv", "Negativ", "Blandet", "Ingen"):
            assert f"| {ord_} |" in tekst_, ord_
        assert {"Klikk", "sjekk 1", "standardavvik", "uten vekt"} <= set(ikke_bruk())
        assert "opp" not in ikke_bruk() and "oransje" not in ikke_bruk()

    def test_median_er_valgt_bort(self):
        """Gjennomgangen 11.12 (T5, spørsmål 42, svaret 12.12 kl. 00:45):
        ville feilet uten både «median» og «medianen» i «Ikke bruk», eller
        med unntaket for «Median» om omsetningen."""
        assert {"median", "medianen"} <= set(ikke_bruk())
        assert "«Median» om omsetningen" not in ORDLISTA.read_text(encoding="utf-8")

    def test_hvert_om_har_en_regel(self):
        """Gjennomgangen 11.12 (T5): ville feilet med et ord med «om …» i
        ordlista som vakten ikke har en regel for, eller uten ordene."""
        ordene = om_ordene()
        assert {"opp", "ned", "oransje", "i går"} <= {o for o, _ in ordene}, ordene
        assert all(om in OM_REGLENE for _, om in ordene), ordene

    def test_om_regelen_finner_retningen(self):
        """Gjennomgangen 11.12 (T5): ville feilet hvis «opp» om retningen
        slapp gjennom, eller «opp» om kursen ble stoppet."""
        assert _om_funn("Alle pekte opp, så retningen er Positiv.")
        assert not _om_funn("Rødt er ned og grønt er opp.")
        assert _om_funn("Den var oransje ved 3 av 3.")
        assert _om_funn("Kursen falt i går.") and not _om_funn("Knappen heter «I går».")
        # Story 8.44 (AK18): «siste børsdag» om rammen, ringen eller streken.
        assert _om_funn("Gul ramme betyr 3 av 3 på siste børsdag.")
        assert not _om_funn("Øverst i hver rad står siste børsdag.")
        assert _om_funn("Den første viser 6 måneder fram til siste børsdag, og dagen grafen viser, er en strek.")
        assert not _om_funn("Den første viser 6 måneder fram til siste børsdag. Dagen grafen viser, er en strek.")
        assert ("siste børsdag", "rammen, ringen eller streken") in om_ordene()

    def test_kildelinja_nevner_demo_boers(self):
        """Gjennomgangen 11.12 (L20, BL17): ville feilet hvis raden
        «kildelinja» bare sa «Oslo Børs», når demoen viser «Demo Børs»
        (_kildelinje.html)."""
        rad = re.search(r"^\| kildelinja \|.*$", ORDLISTA.read_text(encoding="utf-8"), re.M)
        assert rad and "«Demo Børs»" in rad.group(0) and "«Oslo Børs" in rad.group(0), rad
        mal = (ROT / "src" / "templates" / "_kildelinje.html").read_text(encoding="utf-8")
        assert '"Demo Børs" if eksempeltall else "Oslo Børs"' in mal

    def test_lenket_i_readme(self):
        """Regel 19: ville feilet uten lenken i «Dokumentene»."""
        readme = (ROT / "README.md").read_text(encoding="utf-8")
        assert "](docs/ordlista.md)" in readme.split("## Dokumentene", 1)[1]


class TestAK14Vakten:
    def test_hjelpetekstene(self):
        """Ville feilet med «Klikk», «standardavvik» eller «uten vekt» i en
        hjelpetekst, som før 8.42."""
        for noekkel, t in hjelpetekster().items():
            assert not _funn(f"{t.tittel} {t.ren}"), (noekkel, _funn(f"{t.tittel} {t.ren}"))

    def test_sidene_og_omvisningen(self, versjon):
        """Ville feilet med et ord ordlista har valgt bort på en side, i et
        steg i omvisningen eller i en lapp (title), som «Klikk på en rute» på
        Børsometer før 8.42. KI-teksten tas ut, som i test_hjelpetekster.py."""
        sett = set()
        import app as app_modul

        for adresse in SIDENE:
            # Investorsiden i appen finnes bare i demoen (story 10.5).
            if adresse.startswith("/investorside/") and not app_modul.demo_paa():
                continue
            side = _side(versjon, adresse)
            html = re.sub(r'<p class="ki-tekst">.*?</p>', "", side, flags=re.DOTALL)
            # Gjennomgangen 11.12 (T5): «uten retning» er lov bare i KI-oppsettet.
            html = KI_OPPSETTET.sub(" ", html)
            html = KNAPPEN.sub(" ", html)
            synlig = synlig_tekst(html) + " " + " ".join(re.findall(r'title="([^"]*)"', html))
            assert not _funn(synlig), (adresse, _funn(synlig))
            if 'id="omvisning"' in side:
                for steg in dataene(side)["steg"]:
                    if steg["html"]:
                        sett.add(steg["nr"])
                        innhold = f"{steg['tittel']} {tekst(steg['html'])}"
                        assert not _funn(innhold), (adresse, steg["nr"], _funn(innhold))
        assert len(sett) >= 25, sorted(sett)

    def test_malene_uten_kommentarer(self):
        """Ville feilet med et ord ordlista har valgt bort i en mal, også en
        del av en mal som testene over ikke viser."""
        for mal in sorted(MALENE.glob("*.html")):
            tekst_ = re.sub(r"\{#.*?#\}", " ", mal.read_text(encoding="utf-8"), flags=re.DOTALL)
            tekst_ = re.sub(r"<!--.*?-->", " ", tekst_, flags=re.DOTALL)
            # Klassenavn og koden i malen er ikke tekst (som «ma50linje»), men
            # title og aria-label er det.
            tekst_ = re.sub(r"\{%.*?%\}", " ", tekst_, flags=re.DOTALL)
            # Gjennomgangen 11.12 (T5): i {{ … }} er bare tekst i anførselstegn
            # tekst, ikke navnene i koden («omsetning.median»). En tekst med
            # bare små bokstaver uten æøå, tall og bindestrek er et navn i
            # koden, som «median» i linjemerke("median"), og tas ut.
            tekst_ = re.sub(r"\{\{.*?\}\}", lambda m: " ".join(_teksten_i(m.group(0))), tekst_, flags=re.DOTALL)
            tekst_ = re.sub(r'(?<![\w-])(?!title=|aria-label=)[\w-]+="[^"]*"', " ", tekst_)
            assert not _funn(tekst_), (mal.name, _funn(tekst_))

    def test_appens_deler_av_hjelpen(self):
        """Spørsmål 18 og 20: ville feilet med «Klikk» eller «sjekk 2» i appens
        deler av docs/hjelp.md, fra «Demoen». Installasjonen er unntatt, og
        avsnittet om KI-formen og tallene for det vanlige står (Unntakene)."""
        hjelp = HJELP.read_text(encoding="utf-8")
        assert "\n## Demoen" in hjelp
        appens = hjelp.split("\n## Demoen", 1)[1]
        # Gjennomgangen 11.12 (T5, spørsmål 42): tallene er lov bare i
        # avsnittet ordlista nevner, og i avsnittet om KI-teksten tas bare
        # KI-formen ut, ikke hele avsnittet.
        assert AVSNITTET_MED_TALLENE in appens and appens.count(KI_FORMEN) == 1
        for del_ in re.split(r"\n(?=### )", appens):
            unntak = LOV_I_HJELPEN if del_.startswith(AVSNITTET_MED_TALLENE) else frozenset()
            for avsnitt in del_.replace(KI_FORMEN, " ").split("\n\n"):
                assert not _funn(avsnitt, unntak), (avsnitt[:80], _funn(avsnitt, unntak))

    def test_unntakene_slipper_ikke_gjennom_andre_steder(self):
        """Gjennomgangen 11.12 (T5, spørsmål 42): ville feilet hvis «medianen»
        i et annet avsnitt enn det ordlista nevner, eller «uten retning» utenfor
        KI-oppsettet, slapp gjennom, som «regnes medianen av kursene i appen»
        i «Hvordan følger jeg andre aksjer?» før svaret."""
        assert _funn("### Hvordan følger jeg andre aksjer?\n\nregnes medianen av kursene", frozenset())
        side = '<div class="ki-oppsett"><p>uten retning</p></div><!-- /ki-oppsett --><p>uten retning</p>'
        assert _funn(synlig_tekst(KI_OPPSETTET.sub(" ", side)))
        assert not _funn(synlig_tekst(KI_OPPSETTET.sub(" ", side.rsplit("<p>", 1)[0])))


# AK15: de gamle tekstene på de lave stedene i avvikslista, som ikke vakten
# over fanger. (fil, gammel tekst, nummeret i avvikslista).
GAMLE = (
    ("src/hjelpetekster.py", "større endring enn indeksen, slik tallene vises, og lik teller ikke", "O7"),
    ("src/hjelpetekster.py", "Det er ikke en femte retning", "O8"),
    ("src/hjelpetekster.py", "delt på medianen", "O6"),
    ("src/templates/index.html", "En oransje strek", "O18"),
    ("src/templates/aksje.html", "Velg en dag med kurs for å se hele siden", "O22"),
    ("src/templates/innstillinger.html", "I demoen er noen skrevet for hånd, og merket slik.", "O23"),
    ("docs/hjelp.md", "trykk «Vis dagen»", "O35"),
    ("docs/hjelp.md", "Med datoen og «Vis dagen»", "O35"),
    ("docs/hjelp.md", "i pillen med oransje ring", "O36"),
    ("docs/hjelp.md", "dagen du har valgt med «Vis dagen»", "O39"),
    ("docs/hjelp.md", "fordi signalet bare er målt på aksjer som omsettes mer", "O40"),
    ("docs/hjelp.md", "Med «Vis dagen» for en dag", "O41"),
    ("docs/hjelp.md", "I demoen er noen skrevet for hånd", "O38"),
)


class TestAK15DeLaveStedene:
    @pytest.mark.parametrize("fil, gammel, nr", GAMLE, ids=[g[2] + "-" + g[1][:20] for g in GAMLE])
    def test_den_gamle_teksten_er_borte(self, fil, gammel, nr):
        """Ville feilet med den gamle teksten på stedet i avvikslista."""
        assert gammel not in (ROT / fil).read_text(encoding="utf-8"), nr

    def test_de_nye_tekstene(self):
        """Ville feilet uten forslagene i avvikslista for O7, O8, O9, O11 og O12."""
        h = {k: f"{t.tittel} {t.ren}" for k, t in hjelpetekster().items()}
        assert (
            "som steg mer eller falt mindre enn indeksen, med tallene slik de står. Lik teller ikke."
            in h["hovedindeksen"]
        )
        assert "«Ingen» betyr at sjekkene ble regnet, men ingen slo ut." in h["ukjent"]
        assert "Slår ut når endringen er større enn aksjen vanligvis svinger." in h["bevegelse"]
        assert "Slår ut over 1,5 ganger det vanlige." in h["interesse"]
        assert "Sjekkene som slo ut, teller like mye i summen." in h["sjekkene"]


class TestSpoersmaal26Kortene:
    def test_kortene_sier_det_vanlige(self):
        """Gruppens svar 11.12 kl. 11:20 på spørsmål 26: ville feilet med
        «standardavvik», «medianvolumet» eller «× medianen» i kortene."""
        from aksjedetalj import hva_den_maaler, regelen
        from signalberegning import STANDARD, _bevegelsesforklaring, _interesseforklaring

        assert hva_den_maaler("Interesse") == "Dagens volum mot det vanlige de siste 20 børsdagene."
        assert (
            regelen("Bevegelse") == "En endring større enn aksjen vanligvis svinger, gir +1 eller -1, etter retningen."
        )
        assert regelen("Interesse") == "Mer enn 1,5 ganger det vanlige gir +1 eller -1, etter dagens kursendring."
        assert _bevegelsesforklaring(-0.034, 0.012).endswith("mot vanlig sving på 1,2 %")
        assert _interesseforklaring(4.95, STANDARD) == "volum 4,95 ganger det vanlige"
        assert _interesseforklaring(None, STANDARD) == "–, det vanlige volumet de 20 dagene før er 0"
        tekst_ = " ".join(
            [hva_den_maaler(n) for n in ("Trend", "Bevegelse", "Interesse")]
            + [regelen(n) for n in ("Trend", "Bevegelse", "Interesse")]
            + [
                _bevegelsesforklaring(0.01, 0.02),
                _interesseforklaring(2.0, STANDARD),
                _interesseforklaring(None, STANDARD),
            ]
        )
        assert not _funn(tekst_), _funn(tekst_)

    def test_malen_har_ikke_sjekk_og_nummer(self):
        """Ville feilet med «Sjekk {{ sjekk.nummer }}» i kortet, som før 11.12."""
        mal = (MALENE / "aksje.html").read_text(encoding="utf-8")
        assert "Sjekk {{ sjekk.nummer }}" not in mal


class TestAK16DineEgneAksjer:
    def test_setningen_fra_1536_med_tallene_fra_valg(self, monkeypatch):
        """Spørsmål 16: ville feilet med 18 og 32 skrevet inn, eller uten
        setningen fra svaret 10.12 kl. 15:36. Testen bytter TAK og GRENSE_MNOK."""
        t = hjelpetekster()["dine_egne_aksjer"].ren
        assert "Appen følger opptil 18 aksjer." in t
        assert (
            "Under 32 MNOK om dagen merkes «Utenfor målingen»: kan følges, men grensene i sjekkene er satt ut "
            "fra aksjer som handles mer." in t
        )
        monkeypatch.setattr(valg, "TAK", 17)
        monkeypatch.setattr(valg, "GRENSE_MNOK", 33.0)
        t = hjelpetekster_modul.hjelpetekster()["dine_egne_aksjer"].ren
        assert "Appen følger opptil 17 aksjer." in t and "Under 33 MNOK" in t
        assert "18" not in t and "32" not in t


class TestAK17Spoersmaal43:
    def test_demoen_har_setningen_og_den_ekte_ikke(self, versjon):
        """Ville feilet med den korte setningen i demoen, eller setningen i
        den ekte versjonen."""
        import app as app_modul

        side = tekst(_side(versjon, "/innstillinger"))
        assert (DEMO_FOR_HAAND in side) is app_modul.demo_paa()
        assert "I demoen er noen skrevet for hånd" not in side

    def test_hjelpen_siterer_konstanten(self):
        """Ville feilet hvis docs/hjelp.md siterte den korte setningen."""
        assert f"«{DEMO_FOR_HAAND}»" in HJELP.read_text(encoding="utf-8")
