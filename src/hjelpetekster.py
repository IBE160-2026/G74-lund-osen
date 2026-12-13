"""Hjelpetekstene bak «?» - story 8.0b.

Ren logikk. Fila leser ingen filer og gjoer ingen kall. Alle tekstene staar
her og ikke i malene, saa et ord kan endres ett sted. Min liste (8.3) skal
bruke de samme.

Tallene som er parametre, hentes fra Parametre og skrives med tall() (regel
21). Da kan ikke hjelpen si én ting mens koden gjoer en annen. Tallene som er
maalinger, staar som egne konstanter med kilden sin.

Hver tekst har kildene sine: en fil i repoet og et sted i den, ordrett, som en
test slaar opp. Teksten sier bare det koden gjoer og det kilden sier, og den
gir ikke raad (NFR-06). Retningen forklares med ordene og symbolene fra
RETNINGSVISNING (FR-704, FR-103), ikke med egne ord.

Tekstene ble godkjent av gruppen 11.10 kl. 11:33, med endringene i
spesifikasjonen. Story 8.0c (godkjent 13.10 kl. 15:36): hvert «?» staar ved
det det forklarer, hver tekst har hoeyst 3 setninger utenom grensene og
skjevhet, og retningen forklares med +1 og -1 (FR-704, rettet 13.10).
"""

import re
from dataclasses import dataclass, field, replace

import valg
from demo import SLUTTDATO
from markedsoversikt import (
    RETNINGSVISNING,
    SJEKKBOKSTAVER,
    UKJENT_RETNING,
    Retningsvisning,
    grensen_som_tekst,
)
from perioder import UKEDAGER
from signalberegning import (
    BLANDET,
    INGEN,
    NEGATIV,
    POSITIV,
    STANDARD,
    Parametre,
    nodvendige_dager,
)
from tallformat import HARDT_MELLOMROM, tall
from valg import INDEKSKALL, KALL_PER_AKSJE, KVOTE

# Kildene, som stier fra roten av repoet.
PRD = "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md"
BEGRUNNELSER = "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/begrunnelser.md"
MAALINGER = "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/malinger.md"
SIGNALBEREGNING = "src/signalberegning.py"
MARKEDSOVERSIKT = "src/markedsoversikt.py"
AKSJEDETALJ = "src/aksjedetalj.py"
APP = "src/app.py"
# Story 8.19: neste henting i stripa.
BOERSDAG = "src/boersdag.py"
INDEX_MAL = "src/templates/index.html"
# Story 8.6: hovedindeksen og søylene står i en delmal, som oversikten og
# børsometeret bruker.
HOVEDINDEKS_MAL = "src/templates/_hovedindeks.html"
BOERSOMETER = "src/boersometer.py"
HOVEDINDEKS = "src/hovedindeks.py"
GRAF = "src/graf.py"
AKSJE_MAL = "src/templates/aksje.html"
PERIODER = "src/perioder.py"
PERIODE_MAL = "src/templates/_perioder.html"
HISTORIKK = "src/historikk.py"
# Gruppens svar 04.11 kl. 22:23, 3: hjelpen ved KI-delen, slått opp her.
KI_GRUNNLAG = "src/ki_grunnlag.py"
DAGENE = "src/dagene.py"
KI_KONTROLL = "src/ki_kontroll.py"
KI_VISNING = "src/ki_visning.py"
MOENSTRENE = "src/moenstrene.py"
# Story 2.12: å velge og bytte aksjer.
VALG = "src/valg.py"
FERDIGE_LISTER = "src/ferdige_lister.py"
# Story 10.6: teksten om dagen paa forsiden.
DAGSGRUNNLAG = "src/dagsgrunnlag.py"
KI_DAGEN = "src/ki_dagen.py"

# FR-701: tre sjekker, ingen fjerde.
ANTALL_SJEKKER = 3

# Maalingene bak grensene (malinger.md §7.4 og §9). De er ikke parametre: de
# sier hva grensene ble kontrollert mot.
#
# Grensene som ble maalt, staar for seg og ikke fra Parametre: teksten om
# maalingen sier hvilke verdier som ble kontrollert, og det var disse. En test
# krever at STANDARD er lik dem, saa en ny grense i Parametre stopper testene
# til grensen er maalt og teksten rettet (gjennomgangen av 8.0b).
MAALTE_GRENSER = Parametre(
    noytralsone=0.02,
    volumfaktor=1.5,
    volatilitet_vindu=20,
    volum_vindu=20,
    terskel=2,
)
MAALTE_BOERSDAGER = 199
MAALTE_AKSJER = 15
MAALT_PERIODE = "fra desember 2025 til september 2026"

# Retningen over de 199 dagene, andel av aksjedagene med utslag
# (malinger.md §7.4, begrunnelser.md §6, rettet 03.10).
ANDEL_POSITIV = 60.0
ANDEL_NEGATIV = 29.5

# Betingelsen for hver retning, med ordene i FR-704 (rettet 13.10: +1 og -1,
# ikke «peker opp» og «peker ned»). Ordet og symbolet foran kommer fra
# RETNINGSVISNING.
# Story 8.38 (AK25): som rader, med retningen og +1 og -1 som merker.
_RETNINGSBETINGELSE = {
    POSITIV: "alle sjekkene som slo ut, ga ⟦+1⟧.",
    NEGATIV: "alle sjekkene som slo ut, ga ⟦-1⟧.",
    BLANDET: "noen av sjekkene som slo ut, ga ⟦+1⟧, og noen ⟦-1⟧.",
    INGEN: "ingen av sjekkene slo ut, og styrken er 0.",
}

# Story 8.38 (AK24, del 2): radene i hjelpen for Signalstyrke, fra antallet
# sjekker ned til 1. Ordene for antallet står med tall i merket foran.
_ANTALL_SOM_ORD = {1: "én", 2: "to", 3: "tre"}


def _styrkerad(n: int, terskel: int) -> str:
    if n == ANTALL_SJEKKER:
        # Spørsmål 3 (svaret 09.12 kl. 20:50): «alle tre» bare rett etter
        # merket «3 av 3», der tallet står med sifre (designregler §4).
        forklaring = f"alle {_ANTALL_SOM_ORD[n]} slo ut"
    elif n >= terskel:
        forklaring = f"{_ANTALL_SOM_ORD[n]} slo ut: står under «Skilte seg ut»"
    else:
        forklaring = f"{_ANTALL_SOM_ORD[n]} slo ut, uten ring"
    return f"⟦{n} av {ANTALL_SJEKKER}⟧ {forklaring}"


# Story 8.38 (AK24-AK26, gruppens svar 09.12 kl. 20:50): et resultat i en
# hjelpetekst står som det samme merket som i tabellen. I teksten skrives
# merket mellom ⟦ og ⟧, og _hjelp.html tegner det med makroene i
# _brikker.html, så ingen merker skrives som tekst i malene:
#   ⟦+1⟧ ⟦0⟧ ⟦-1⟧        en brikke med verdien, uten bokstav
#   ⟦T +1⟧               brikken fra tabellen, med bokstaven for sjekken
#   ⟦3 av 3⟧             styrken, med ring fra terskelen
#   ⟦Positiv⟧ ⟦Ukjent⟧   retningen i pillen fra tabellen
#   ⟦ramme-gul⟧          ruta fra børsometeret, uten tekst
MERKE = re.compile(r"⟦([^⟧]+)⟧")
_RETNINGENE = {**RETNINGSVISNING, UKJENT_RETNING.tekst: UKJENT_RETNING}
_SJEKKNAVN = dict(SJEKKBOKSTAVER)
RAMMENE = ("ramme-gul", "ramme-moerk", "uten-ramme")


@dataclass(frozen=True)
class Merke:
    """Et merke i en hjelpetekst. tekst er det som leses, som i tabellen."""

    slag: str
    tekst: str
    verdi: str = ""
    bokstav: str = ""
    navn: str = ""
    styrke: int = 0
    antall: int = 0
    terskel: int = 0
    retning: Retningsvisning | None = None
    klasse: str = ""


def les_merke(innhold: str, terskel: int) -> Merke:
    """Merket mellom ⟦ og ⟧, eller ValueError for et merke malen ikke kjenner."""
    if innhold in ("+1", "0", "-1"):
        return Merke("verdi", innhold, verdi=innhold)
    if m := re.fullmatch(r"([TBI]) ([+-]1|0)", innhold):
        return Merke("brikke", innhold, verdi=m[2], bokstav=m[1], navn=_SJEKKNAVN[m[1]])
    if m := re.fullmatch(r"(\d+) av (\d+)", innhold):
        return Merke("styrke", innhold, styrke=int(m[1]), antall=int(m[2]), terskel=terskel)
    if innhold in _RETNINGENE:
        visning = _RETNINGENE[innhold]
        return Merke("retning", f"{visning.symbol} {visning.tekst}", retning=visning)
    if innhold in RAMMENE:
        return Merke("ramme", "", klasse=innhold)
    raise ValueError(f"Ukjent merke ⟦{innhold}⟧ i hjelpetekster.py")


@dataclass(frozen=True)
class Hjelpetekst:
    """En tekst i hjelpevinduet. tittel staar i fet skrift foran teksten,
    og er tom naar teksten er en hel setning.

    kilder er par av (fil, sted): fila fra roten av repoet, og tekst som
    staar ordrett i den.

    Story 8.38: tekst kan ha merker mellom ⟦ og ⟧ (se MERKE). ren er teksten
    slik den leses, deler er teksten og merkene i rekkefølge for malen, og en
    tekst som begynner med et merke, er en rad: merket og en kort forklaring.
    """

    tittel: str
    tekst: str
    kilder: tuple[tuple[str, str], ...]
    terskel: int = field(default=STANDARD.terskel, compare=False)

    @property
    def deler(self) -> tuple[str | Merke, ...]:
        biter = MERKE.split(self.tekst)
        return tuple(les_merke(b, self.terskel) if i % 2 else b for i, b in enumerate(biter) if i % 2 or b)

    @property
    def merker(self) -> tuple[Merke, ...]:
        return tuple(d for d in self.deler if isinstance(d, Merke))

    @property
    def er_rad(self) -> bool:
        return self.tekst.startswith("⟦")

    @property
    def ren(self) -> str:
        """Teksten slik den leses, med teksten i merkene."""
        # Bare vanlige blanke slås sammen: \s fanger også hardt mellomrom (regel 21).
        return re.sub(r"[ \t\r\n]+", " ", "".join(d.tekst if isinstance(d, Merke) else d for d in self.deler)).strip()

    @property
    def uten_merker(self) -> str:
        """Teksten uten merkene. Ordene i merkene telles ikke (spørsmål 4)."""
        return re.sub(r"[ \t\r\n]+", " ", MERKE.sub("", self.tekst)).strip()


def _ord_med_eller(tall_: list[int]) -> str:
    """«2 eller 3», «3», «1, 2 eller 3»."""
    tekster = [str(n) for n in tall_]
    return tekster[0] if len(tekster) == 1 else f"{', '.join(tekster[:-1])} eller {tekster[-1]}"


def _vis(verdi: float, slag: str) -> str:
    """Tallet som tekst etter regel 21, eller ValueError hvis det ikke kan
    vises uten aa rundes av. Da ville hjelpen vist en annen grense enn den
    koden bruker, for eksempel «1,3» for en volumfaktor paa 1,25."""
    tekst = tall(verdi, slag)
    tilbake = float(tekst.replace(HARDT_MELLOMROM, "").removesuffix("%").replace(",", "."))
    if abs(tilbake - verdi) > 1e-9:
        raise ValueError(f"{verdi} vises som {tekst!r} med slaget {slag!r}. Rett desimalene i tallformat.py")
    return tekst


def _grensene(m: Parametre) -> str:
    """Grensene som ble maalt, i den rekkefoelgen teksten nevner dem."""
    if m.volatilitet_vindu == m.volum_vindu:
        vinduene = f"de to vinduene på {_vis(m.volatilitet_vindu, 'heltall')} børsdager"
    else:
        vinduene = f"vinduene på {_vis(m.volatilitet_vindu, 'heltall')} og {_vis(m.volum_vindu, 'heltall')} børsdager"
    return (
        f"{_vis(m.noytralsone * 100, 'grense')}, {_vis(m.volumfaktor, 'faktor')} ganger, "
        f"{vinduene} og terskelen {_vis(m.terskel, 'heltall')}"
    )


# Story 8.26 (gruppens ønske 11.11 kl. 19:51, tillegg 8): hvorfor en aksje
# står med «ingen kurser ennå», likt overalt der det står.
# Story 8.26 (gruppens svar 12.11 kl. 10:16, spørsmål 10, tillegg 22): ikke
# «nettopp er lagt til og venter på hentingen», fordi en aksje som venter,
# står med «venter på henting». Det som skjer ved neste henting, er
# valg.uten_rader: en aksje brukeren har valgt selv, tas ut.
UTEN_KURSER_HVORFOR = (
    "EODHD har ikke gitt kurser for aksjen. Gir EODHD ingen kurser ved neste henting heller, "
    "slutter appen å følge en aksje du har valgt selv."
)
# Story 8.35 (gruppens svar 07.12 kl. 01:12): demoen har ingen aksje uten
# kurser fra start, så setningen «I demoen er Matfjord Merkevarer med vilje
# uten kurser …» (DEMO_UTEN_KURSER, tillegg 8 i 8.26) er tatt ut.

# Story 8.26 (tillegg 7): styrkene under terskelen, «0 eller 1», regnet av
# Parametre så ordene følger terskelen.
UNDER_TERSKELEN = " eller ".join(str(n) for n in range(STANDARD.terskel))
# Story 8.38 (AK26): det samme med styrkene som merker, «⟦0 av 3⟧ eller ⟦1 av 3⟧».
UNDER_TERSKELEN_MERKER = " eller ".join(f"⟦{n} av {ANTALL_SJEKKER}⟧" for n in range(STANDARD.terskel))
# Gjennomgangen av 8.38 (BL9): rammen i børsometeret følger
# boersometer.ramme(), mørk ved ANTALL_SJEKKER - 1, ikke terskelen. Én konstant
# for «uten ramme» i «Slik leser du børsometeret» og i hjelpen.
UTEN_RAMME_MERKER = " eller ".join(f"⟦{n} av {ANTALL_SJEKKER}⟧" for n in range(ANTALL_SJEKKER - 1))

# Story 8.26 (gruppens svar 11.11 kl. 18:09, tillegg 5): hvorfor den første
# knappen i periodevalget heter «Fredag» i demoen. Dagen og datoen fra
# demodataene (SLUTTDATO), ikke skrevet inn for hånd.
# Gjennomgangen (VG3): uten eksemplene, så vinduene holder seg under 60 ord;
# «I dag», «I går» og ukedagen står i docs/hjelp.md.
FOERSTE_KNAPP = "Den første knappen heter etter dagen kursene er fra."
DEMO_FOERSTE_KNAPP = (
    f"I demoen er det {UKEDAGER[SLUTTDATO.weekday()].lower()} {SLUTTDATO:%d.%m}, den siste dagen med oppdiktede kurser."
)


def _grense_mnok() -> str:
    """Grensen for «Utenfor målingen» som i valg.omsetningslinje(), lest når
    tekstene lages (gjennomgangen av 8.38, AKF11)."""
    import valg

    return valg.hel_mnok(valg.GRENSE_MNOK)


def _nivaanavn() -> dict[str, str]:
    """Story 8.44 (AK47, gruppens svar 12.12 kl. 19:15): navnene på nivåene
    slik «Følg en aksje» viser dem (ferdige_lister.omsetningsfilter), med
    tallene fra GRENSE_MNOK, NIVAAGRENSE_MNOK og hel_mnok(). Inne i
    funksjonen, som _grense_mnok()."""
    import ferdige_lister

    return dict(ferdige_lister.omsetningsfilter())


def hjelpetekster(p: Parametre = STANDARD) -> dict[str, Hjelpetekst]:
    """Alle hjelpetekstene, med tallene fra p. Teksten om maalingen bruker
    MAALTE_GRENSER, fordi den sier hva som ble maalt."""
    sone = _vis(p.noytralsone * 100, "grense")
    import ferdige_lister

    nivaa = _nivaanavn()
    grense, nedre = ferdige_lister.nivaagrensene()
    # Gruppens svar 04.11 kl. 09:58. Her, fordi boersometer.py importerer
    # denne modulen.
    from boersometer import GRENSE_STERK

    soeylegrense = _vis(GRENSE_STERK, "grense")
    # Story 8.38 (AK51): her, fordi omsetning.py importerer hentingen.
    # Svaret på S1 (BL1): ikke fra omsetning.py, som importerer hentingen.
    from boerslista import boerslista_dato

    faktor = _vis(p.volumfaktor, "faktor")
    ma = _vis(p.ma_vindu, "heltall")
    volatilitet = _vis(p.volatilitet_vindu, "heltall")
    volum = _vis(p.volum_vindu, "heltall")
    terskel = _vis(p.terskel, "heltall")
    dager = _vis(nodvendige_dager(p), "heltall")

    tekster = {
        "selskap": Hjelpetekst(
            "",
            # Story 8.15b (gjennomgangen, ECH2): «?» står ved en lenke som
            # sorterer, så teksten sier hva hvert klikk gjør.
            # Story 8.3: stjernen foran navnet, i samme celle.
            # Story 8.42 (O1, O2, gruppens svar 10.12 kl. 20:05): «Trykk», som ordlista.
            # Story 8.44 (AK47, steg 3, gruppens svar 12.12 kl. 19:25 på S3): kortere innledning.
            "Trykk på et navn for å se sjekkene, tallene bak og kursgrafen. "
            "«Selskap» sorterer A til Å, og et nytt trykk Å til A. "
            "Stjernen legger aksjen i Min liste, og et nytt trykk tar den ut.",
            (
                (INDEX_MAL, '<a href="{{ aksjelenke(rad.aksje.symbol) }}">'),
                (INDEX_MAL, 'class="stjerneknapp'),
                (INDEX_MAL, 'sorterlenke("selskap", "Selskap")'),
                (AKSJE_MAL, '<p class="maalt">Målt mot'),
                (AKSJE_MAL, 'class="kurslinje"'),
            ),
        ),
        # Story 8.6 (FR-106, avgjørelsen 22.10 kl. 23:19): børsometeret.
        # Story 8.20b (U95, svaret 06.11 kl. 23:07): høyst 60 ord i vinduet,
        # og resten i docs/hjelp.md, «Hva viser børsometeret?».
        # Story 8.39 (spørsmål 14): overskriften, i den første setningen, fordi
        # teksten har høyst tre setninger og vinduet 60 ord.
        # Gjennomgangen 11.12 (T6 og BL8): «når den kan», fordi overskriften er
        # «Børsometer» uten en bransje som telles, og «som». «samlet» og «og»
        # er tatt ut, og «ruta» står for «en rute», så vinduet holder 60 ord.
        # Story 8.42 (O1, gruppens svar 10.12 kl. 20:05): «Trykk», som ordlista.
        "boersometeret": Hjelpetekst(
            "Børsometer:",
            "én rute per aksje etter bransje; overskriften sier hvilke bransjer som steg og falt mest, når "
            "den kan. Fargen er endringen, i fem trinn. Trykk på ruta for å se aksjen.",
            (
                (PRD, "#### FR-106 — Børsometeret"),
                (BOERSOMETER, "def fargetrinn("),
                (BOERSOMETER, "def bygg_boersometer("),
                (BOERSOMETER, "def overskriften("),
            ),
        ),
        # Story 8.20b (svaret 06.11 kl. 22:57): størrelsen og rammen.
        "boersometeret_ruta": Hjelpetekst(
            "",
            "For én dag følger størrelsen volumet mot vanlig, og for en periode er rutene like store.",
            ((BOERSOMETER, "def vekt("),),
        ),
        # Story 8.38 (AK25): rammen som rader, med ruta fra børsometeret og
        # styrken som merker.
        "ramme_gul": Hjelpetekst(
            "",
            f"⟦ramme-gul⟧ ⟦{ANTALL_SJEKKER} av {ANTALL_SJEKKER}⟧ den dagen: gul ramme",
            ((BOERSOMETER, "def ramme("), ("src/templates/boersometer.html", 'class="proeve ramme-gul"')),
        ),
        "ramme_moerk": Hjelpetekst(
            "",
            # Mørk ved ANTALL_SJEKKER - 1, som boersometer.ramme(), ikke ved terskelen.
            f"⟦ramme-moerk⟧ ⟦{ANTALL_SJEKKER - 1} av {ANTALL_SJEKKER}⟧ den dagen: mørk ramme",
            ((BOERSOMETER, "def ramme("), ("src/templates/boersometer.html", 'class="proeve ramme-moerk"')),
        ),
        "ramme_uten": Hjelpetekst(
            "",
            f"⟦uten-ramme⟧ uten ramme: {UTEN_RAMME_MERKER}",
            ((BOERSOMETER, "def ramme("), ("src/templates/boersometer.html", 'class="proeve uten-ramme"')),
        ),
        # Story 8.23 (tillegg 3, gruppens svar kl. 15:54): «?» ved «Endring» og
        # «Volum mot vanlig» i tabellen på Børsometeret, og snittet i bransjeraden.
        "boersometer_endring": Hjelpetekst(
            "Endring:",
            # Story 8.38 (AK56, spørsmål 41): samme ord som «endring», fordi begge
            # regnes av endring_i_prosent fra raden før i serien.
            "endringen i sluttkursen fra forrige dag med kurs, eller for perioden du har valgt, justert for utbytte og splitt. "
            # Story 8.42 (O5, gruppens svar 10.12 kl. 20:05): «teller like mye», som ordlista.
            # Story 8.44 (AK47, steg 3, gruppens svar 12.12 kl. 19:25 på S5): kortere innledning.
            "Snitt er snittet for aksjene i bransjen som har kurs, og de teller like mye.",
            (
                (BOERSOMETER, "def snitt("),
                (BOERSOMETER, "endringer = [r.endring for r in ruter if r.endring is not None]"),
            ),
        ),
        "boersometer_volum": Hjelpetekst(
            "Volum mot vanlig:",
            f"dagens volum mot det vanlige de {p.volum_vindu} børsdagene før. Lavt er under 1, vanlig fra 1 "
            f"til og med {faktor}, og høyt over {faktor}, som gir utslag på interesse.",
            (
                (BOERSOMETER, "def stoerrelse("),
                (BOERSOMETER, "if volumforhold > p.volumfaktor:"),
                (BOERSOMETER, "if volumforhold < 1:"),
                (SIGNALBEREGNING, "volumfaktor"),
            ),
        ),
        # Story 2.9 (FR-104): delen over tabellen.
        "hovedindeksen": Hjelpetekst(
            "Hovedindeksen:",
            # Story 8.17a (gruppens svar 30.10 kl. 12:21, e): tabellens dag.
            # Story 8.2b, a (U26): kortere, og søylene i et eget vindu.
            # Gjennomgangen av 8.2b (VG2): «med kurs samme dag» står igjen.
            "verdien den dagen tabellen viser, og endringen i prosent fra "
            # Story 8.42 (O7, gruppens svar 10.12 kl. 20:05): regelen i FR-104 står, med enklere ord.
            "børsdagen før. «Gikk bedre» teller aksjene med kurs samme dag som "
            "steg mer eller falt mindre enn indeksen, med tallene slik de står. Lik teller ikke.",
            (
                (PRD, "#### FR-104 — Hovedindeksen i markedsoversikten"),
                (PRD, "«Bedre» avgjøres på endringen slik den vises, og lik er ikke bedre."),
                (HOVEDINDEKS, "def er_bedre("),
            ),
        ),
        # Story 8.26 (gruppens svar 11.11 kl. 17:06): hvilken indeks det er,
        # i begge versjonene, først i vinduet ved Hovedindeksen.
        "hovedindeksnavnet": Hjelpetekst(
            "",
            # Story 8.44 (AK47, gruppens svar 12.12 kl. 19:15): setningen om DEMIX
            # er en egen tekst, som bare vises i demoen.
            "OSEBX er hovedindeksen på Oslo Børs.",
            (("src/indeksdata.py", 'HOVEDINDEKS = Indeks("OSEBX"'),),
        ),
        "hovedindeksnavnet_demo": Hjelpetekst(
            "",
            "I demoen heter den oppdiktede indeksen DEMIX.",
            (("src/demo.py", 'DEMOINDEKS = Indeks("DEMIX"'),),
        ),
        # Story 2.9b (FR-105): søylene under indeksen. Story 8.2b, a (U26):
        # i et eget vindu, og kortere, fordi forklaringen under søylene
        # viser linja.
        "soeylene": Hjelpetekst(
            "Søylene:",
            # Story 8.26 (tillegg 18): høyst 50 ord og høyst tre setninger (8.0c).
            # Gruppens svar 04.11 kl. 09:58: lys og mørk, som i børsometeret.
            f"endringen for hver aksje, fra størst fall til størst stigning, mørk fra {soeylegrense} opp eller ned. "
            # Gjennomgangen av 8.2b (VG2): grå ved 0,00 % står igjen.
            "Den stiplede linja er indeksen: grønn når den steg, rød når den falt, grå ved 0,00 %. "
            # Story 8.2a, c (U20): symbolet over søyla er en lenke.
            # Lenken under søylene til børsometeret forklarer seg selv (tillegg 18).
            # Story 8.44 (AK13, spørsmål 11): symbolet følger dagen.
            "Et gult bransjesymbol er ⟦3 av 3⟧ den dagen.",
            (
                (PRD, "#### FR-105 — Søylene under hovedindeksen"),
                (HOVEDINDEKS_MAL, 'class="til-boersometer"'),
                (HOVEDINDEKS_MAL, '<a class="etikett'),
                (PRD, "Indeksens endring er en stiplet linje, grønn når indeksen steg og rød når den"),
                (HOVEDINDEKS, "def bygg_soeyler("),
                (HOVEDINDEKS_MAL, 'class="indekslinje'),
                (APP, "def soeylestyrke("),
                (BOERSOMETER, "GRENSE_STERK = "),
            ),
        ),
        "sluttkurs": Hjelpetekst(
            "Sluttkurs:",
            "kursen ved børsens stengning siste børsdag i dataene, uten utbyttejustering.",
            # Story 8.26 (tillegg 1): fotnoten i index.html er borte, så kilden
            # er PRD-en alene.
            ((PRD, "| Sluttkurs | `close` for siste børsdag |"), (PRD, "Sluttkursen vises som `close`")),
        ),
        # U5 i docs/ux-logg.md (story 2.7b): paa aksjesiden er sluttkursen for
        # dagen siden viser, ogsaa en dag valgt med «Velg dag» (8.16b).
        # Story 8.20a (del E og J): «Vis dagen», og teksten fra utkastet.
        "sluttkurs_aksje": Hjelpetekst(
            "Sluttkurs:",
            "kursen ved børsens stengning den dagen siden viser, uten utbyttejustering. "
            "Dagen står under navnet øverst: siste børsdag i dataene, eller dagen du valgte.",
            ((PRD, "| Sluttkurs | `close` for siste børsdag |"), (AKSJE_MAL, "{{ detalj.dato|dato }}")),
        ),
        # Story 2.7b: historikken nederst paa aksjesiden.
        "historikken": Hjelpetekst(
            "Signalet dag for dag:",
            # Story 8.2b, b (U16): det som er tatt ut av ingressen.
            # Story 8.20a (del E): hoeyst 60 ord. Pilene staar ved maaneden.
            # Story 8.26 (tillegg 18, ønsket 11.11 kl. 22:09): høyst 50 ord, én ting per setning.
            # Story 2.17 (gruppens svar 14.11 kl. 05:41-05:49): dagene i ettertid.
            # Story 8.42 (O4, gruppens svar 10.12 kl. 20:05): «i ettertid» med ordene fra forklaringen over kalenderen.
            # Story 8.44 (AK33, gruppens svar 11.12 kl. 20:46): og hvorfor. Siste
            # setning er kortet inn, så hjelpen fortsatt er høyst 50 ord. «fra
            # kursene» er tatt ut, så den er høyst 50 ord også med ordene i
            # merket, som testen fra 8.26 teller (docs/hjelp.md sier det).
            "det appen skrev hver børsdag, aldri regnet på nytt; «i ettertid» er regnet senere, "
            "fordi appen ikke hentet den kvelden. "
            f"Uka og måneden teller dagene med signalstyrke {terskel} eller mer, og "
            f"⟦{ANTALL_SJEKKER} av {ANTALL_SJEKKER}⟧ har ring. "
            "Trykk på en dag med kurs for å se dagen.",
            (
                (AKSJE_MAL, "Signalet dag for dag"),
                (HISTORIKK, "Signalet regnes aldri her"),
                (AKSJE_MAL, "{{ ettertid(dag.ettertid) }}"),
                (AKSJE_MAL, "{% if uke.vurdert %}{{ uke.skilte_seg_ut }} av {{ uke.vurdert }}"),
            ),
        ),
        # Svar 32 i 8.0d (rettet kl. 13:05): én tekst for oversikten og
        # aksjesiden, og datoene står bare ved endringen på aksjesiden.
        "endring": Hjelpetekst(
            "Endring:",
            # Story 8.2b, b (U31): datoene står alltid på aksjesiden.
            # Story 8.20a (del J): «kursen justert for utbytte», som grafen.
            # Story 8.42 (spørsmål 35, gruppens svar 11.12 kl. 20:20): «og splitt»
            # her og i de andre tekstene, som «Mer om grafen».
            "endringen i prosent fra forrige dag med kurs, regnet på "
            "kursen justert for utbytte og splitt. På aksjesiden står de to dagene ved "
            "endringen, med ukedag og dato.",
            (
                (PRD, "| Endring | Endring i prosent, regnet på "),
                (MARKEDSOVERSIKT, "def endring_i_prosent("),
                (AKSJE_MAL, "fra {{ detalj.forrige_dato|ukedag }} {{ detalj.forrige_dato|dato }} til"),
            ),
        ),
        # Story 8.20a (del J, spoersmaal 10 i 8.20): tittelen som i grafen.
        # Story 8.42, tillegg C og D: navnet i grafen er «Kurs (justert)», og
        # «Mer om grafen» sier «justert for utbytte og splitt» (spørsmål 35).
        "utbyttejustert": Hjelpetekst(
            "Kurs (justert):",
            # Story 8.26 (tillegg 18): EODHD, ikke «kilden».
            # Gjennomgangen 11.12 (L4, BL4): utbytte og splitt, som navnet på
            # linja. «de 3» er tatt ut, så vinduet ved «Endring» holder 60 ord
            # (test_aksjesiden_8_20a.py).
            "EODHD regner kursen om bakover ved hvert nytt utbytte og hver splitt, så et "
            "ordinært utbytte ikke ser ut som et kursfall. Endringen, sjekkene og "
            "kursgrafen bruker den.",
            (
                (PRD, "#### FR-701"),
                (SIGNALBEREGNING, "Kildens justerte kurs regnes om bakover ved hvert nytt"),
                # Gjennomgangen 11.12 (T2, spørsmål 39): setningen om samme
                # justerte kurs for kursen og snittet (FR-202), igjen.
                (AKSJE_MAL, "Kursen og snittet bruker den samme kursen, justert for utbytte og splitt."),
            ),
        ),
        # Story 8.38 (AK17, AK23, del 2, spørsmål 16): ett vindu ved «Oppdatert»
        # på alle seks sidene, med tre korte avsnitt: når kursene sist ble
        # hentet, når nye kan komme, og hva «Ingen kurser ennå» betyr. At
        # oversikten viser det eldste tidspunktet, og detaljene om
        # kveldsjobben, står i docs/hjelp.md.
        "oppdatert": Hjelpetekst(
            "Oppdatert:",
            "når kursene sist ble hentet, i norsk tid.",
            (
                (PRD, "##### Hvor gamle dataene er"),
                (MARKEDSOVERSIKT, "def sidens_tidsstempel("),
            ),
        ),
        "ingen_kurser": Hjelpetekst(
            "Ingen kurser ennå:",
            # Kort, så vinduet holder 60 ord på aksjesiden og Børsometer. At appen
            # slutter å følge en egen aksje uten kurser, står i docs/hjelp.md.
            "appen har ikke fått kurser for aksjen. En aksje som nettopp er tatt inn, får dem ved en senere henting.",
            (
                (MARKEDSOVERSIKT, "class RadUtenData"),
                (MARKEDSOVERSIKT, "def kursene_kommer_tekst("),
                (VALG, "def ikke_forsoekt("),
            ),
        ),
        # Story 8.19 (U60): det som staar bak «Oppdatert …» i den ekte versjonen.
        # Grensen regnes av TIDSGRENSE, som i stripa (grensen_som_tekst).
        # Story 8.38 (AK55, tillegget kl. 21:10): klokkeslettet fra TIDSGRENSE.
        "neste_henting": Hjelpetekst(
            "Neste henting:",
            # Story 8.44 (AK47, gruppens svar 12.12 kl. 19:15): «Demoen henter
            # ikke.» er en egen tekst, som bare vises i demoen.
            f"tidligst {grensen_som_tekst()} en børsdag. Kursene hentes bare hvis appen eller kveldsjobben kjører.",
            (
                (BOERSDAG, "def neste_henting("),
                (MARKEDSOVERSIKT, "def neste_henting_tekst("),
                (APP, "def _neste_henting("),
            ),
        ),
        "neste_henting_demo": Hjelpetekst(
            "", "Demoen henter ikke.", (("src/demo.py", "SLUTTDATO = date(2026, 10, 9)"),)
        ),
        # Story 8.2a, b (U23): en aksje uten kurser har en rad nederst i
        # tabellen, ikke bare navnet under den.
        # Story 8.26 (tillegg 2): «uten data» heter «ingen kurser ennå».
        # Story 9.28 (AA1 i 9.27, gruppens svar 23.11 kl. 23:27): en egen
        # aksje som bare er tatt inn, er ikke forsøkt hentet. Da står denne i
        # stedet for, eller sammen med, «uten_data».
        # Story 8.26 (tillegg 5): ved «?» for periodevalget overalt, og i demoen
        # dagen kursene slutter.
        "foerste_knapp": Hjelpetekst("", FOERSTE_KNAPP, ((PERIODER, "def foerste_knapp("),)),
        "foerste_knapp_demo": Hjelpetekst("", DEMO_FOERSTE_KNAPP, (("src/demo.py", "SLUTTDATO = date(2026, 10, 9)"),)),
        # Story 8.26 (gruppens svar 11.11 kl. 19:48, tillegg 7): det som ikke
        # er merket, med de samme ordene på alle sidene. Rammen på
        # børsometeret, ringen rundt tallet på oversikten, i Min liste og på
        # aksjesiden.
        "uten_ramme": Hjelpetekst(
            "",
            # Story 8.38 (AK26): styrkene som merker.
            # Gjennomgangen av 8.38 (BL9): som boersometer.ramme().
            f"Uten ramme: {UTEN_RAMME_MERKER}.",
            (("src/templates/boersometer.html", 'class="proeve uten-ramme"'), (BOERSOMETER, "def ramme(")),
        ),
        # Story 8.38 (AK24, del 2, gruppens svar 09.12 kl. 20:50): første
        # linje, så én rad per styrke med merket fra tabellen (styrke_3,
        # styrke_2, styrke_1), så utslaget og ringen, og til sist ikke_raad.
        "signalstyrke": Hjelpetekst(
            "Signalstyrke:",
            f"hvor mange av de {ANTALL_SJEKKER} sjekkene som slo ut, fra 0 til {ANTALL_SJEKKER}.",
            (
                (PRD, "#### FR-703 — Signalstyrke"),
                (SIGNALBEREGNING, "def finn_styrke("),
            ),
        ),
        **{
            f"styrke_{n}": Hjelpetekst(
                "",
                _styrkerad(n, p.terskel),
                (
                    (PRD, "#### FR-705"),
                    (INDEX_MAL, "Skilte seg ut <span"),
                    ("src/templates/_brikker.html", "{% macro styrke(verdi, antall, terskel) -%}"),
                ),
            )
            for n in range(ANTALL_SJEKKER, 0, -1)
        },
        "utslag": Hjelpetekst(
            "",
            "Både ⟦+1⟧ og ⟦-1⟧ teller som utslag. Ring rundt tallet betyr "
            # 3 av 3 har alltid ring (styrke() i _brikker.html), også med en terskel over 3.
            f"{_ord_med_eller(sorted(set(range(p.terskel, ANTALL_SJEKKER + 1)) | {ANTALL_SJEKKER}))}.",
            (
                (SIGNALBEREGNING, "def finn_styrke("),
                ("src/templates/_brikker.html", "{% macro styrke(verdi, antall, terskel) -%}"),
            ),
        ),
        "uten_styrke": Hjelpetekst(
            "",
            # Story 8.38 (AK24): del 2 ordrett. At en kort kursserie gir
            # antallet dager, står under teksten på siden og i docs/hjelp.md.
            "«–» i stedet for et tall: ingen vurdering den dagen, og teksten under sier hvorfor.",
            (
                (PRD, "| Signalstyrke | Tom |"),
                (MARKEDSOVERSIKT, "GRUNNTEKST"),
                (MARKEDSOVERSIKT, "def grunn_med_tall("),
                (MARKEDSOVERSIKT, 'IKKE_VURDERT = "ikke vurdert"'),
                (MARKEDSOVERSIKT, 'IKKE_BOERSDAG = "ikke børsdag"'),
                # Story 2.11: «ikke i lista» etter at aksjen gikk ut.
                (MARKEDSOVERSIKT, 'IKKE_I_LISTA = "ikke i lista"'),
            ),
        ),
        "retning": Hjelpetekst(
            "",
            "Retningen sier om sjekkene som slo ut, ga ⟦+1⟧ eller ⟦-1⟧, ikke hvor kursen går videre.",
            ((PRD, "#### FR-103"), (BEGRUNNELSER, "Om de sier noe om kursen videre, er ikke målt (FR-703).")),
        ),
        # Story 8.38 (AK25): én rad per retning, med pillen fra tabellen.
        **{
            noekkel: Hjelpetekst(
                "",
                f"⟦{retning}⟧ {_RETNINGSBETINGELSE[retning]}",
                ((PRD, "#### FR-704 — Retning"), (MARKEDSOVERSIKT, "_SYMBOL_OG_KLASSE")),
            )
            for noekkel, retning in (
                ("positiv", POSITIV),
                ("negativ", NEGATIV),
                ("blandet", BLANDET),
                ("ingen", INGEN),
            )
        },
        "ukjent": Hjelpetekst(
            "",
            # Story 8.26 (tillegg 2): også en aksje uten kurser.
            f"⟦{UKJENT_RETNING.tekst}⟧ det finnes ingen vurdering for dagen, eller aksjen har ingen kurser ennå eller venter på hentingen, og grunnen står under "
            # Story 8.42 (O8, gruppens svar 10.12 kl. 20:05): uten «femte retning», som ordlista.
            f"signalstyrken. «{INGEN}» betyr at sjekkene ble regnet, men ingen slo ut.",
            ((PRD, "«Ukjent» er ikke en femte retning i FR-704"), (MARKEDSOVERSIKT, "UKJENT_RETNING")),
        ),
        # Story 8.20a (del E): vinduet for retningen paa aksjesiden, med
        # betingelsene kort, som i utkastet i spesifikasjonen for 8.20, og én
        # setning om hvorfor retningen oftere er positiv (gruppens svar 07.11
        # kl. 10:33, 2). Maalingen og grensene staar i docs/hjelp.md.
        "retning_aksje": Hjelpetekst(
            "Retning:",
            "om de sjekkene som slo ut, ga ⟦+1⟧ eller ⟦-1⟧, ikke hvor kursen går videre.",
            ((PRD, "#### FR-103"), (BEGRUNNELSER, "Om de sier noe om kursen videre, er ikke målt (FR-703).")),
        ),
        **{
            noekkel: Hjelpetekst(
                "",
                f"⟦{retning}⟧ {betingelse}",
                ((PRD, "#### FR-704 — Retning"), (MARKEDSOVERSIKT, "_SYMBOL_OG_KLASSE")),
            )
            for noekkel, retning, betingelse in (
                ("positiv_aksje", POSITIV, "alle ga ⟦+1⟧."),
                ("negativ_aksje", NEGATIV, "alle ga ⟦-1⟧."),
                ("blandet_aksje", BLANDET, "noen ⟦+1⟧ og noen ⟦-1⟧."),
                ("ingen_aksje", INGEN, "ingen slo ut."),
            )
        },
        "ukjent_aksje": Hjelpetekst(
            "",
            # Gjennomgangen av 8.20a (BH1): at det ikke er en femte retning, staar i
            # docs/hjelp.md, «Hvorfor står det «ikke vurdert»?», fordi vinduet har 60 ord.
            f"⟦{UKJENT_RETNING.tekst}⟧ ingen vurdering for dagen, og grunnen står under kortene.",
            ((PRD, "«Ukjent» er ikke en femte retning i FR-704"), (AKSJE_MAL, '<p class="mangler">')),
        ),
        "oftere_positiv": Hjelpetekst(
            "",
            # Story 8.38 (AK57, spørsmål 42, gruppens svar 09.12 kl. 22:47): som en
            # beskrivelse av perioder, ikke en regel om det som kommer.
            "Positiv har vært vanligere enn negativ i perioder der kursene steg, fordi en trend kan vare i uker.",
            (
                (BEGRUNNELSER, "### Åpent punkt: skjevfordeling mot positiv retning"),
                (BEGRUNNELSER, "Det er en tilstand, som kan vare i uker."),
            ),
        ),
        "trend": Hjelpetekst(
            "Trend:",
            # Story 8.20a (del J): «kursen justert for utbytte».
            f"ligger kursen justert for utbytte og splitt mer enn {sone} over eller under snittet av de siste {ma} børsdagene?",
            ((PRD, "#### FR-701"), (PRD, "#### FR-702"), (SIGNALBEREGNING, "def trend(")),
        ),
        # Story 8.38 (AK25): én rad per verdi, med brikken fra tabellen.
        "trend_pluss": Hjelpetekst("", f"⟦T +1⟧ mer enn {sone} over", ((SIGNALBEREGNING, "def trend("),)),
        "trend_null": Hjelpetekst("", f"⟦T 0⟧ innenfor {sone}", ((SIGNALBEREGNING, "def trend("),)),
        "trend_minus": Hjelpetekst("", f"⟦T -1⟧ mer enn {sone} under", ((SIGNALBEREGNING, "def trend("),)),
        "bevegelse": Hjelpetekst(
            "Bevegelse:",
            f"endringen fra børsdagen før, mot de vanlige svingningene de "
            # Story 8.42 (O9, gruppens svar 10.12 kl. 20:05): grensen står i docs/hjelp.md.
            f"{volatilitet} børsdagene før. Slår ut når endringen er større enn aksjen vanligvis svinger. "
            "Måles mot hvor mye akkurat denne "
            f"aksjen pleier å svinge.",
            (
                (PRD, "#### FR-701"),
                (SIGNALBEREGNING, "def bevegelse("),
                (BEGRUNNELSER, "så en rolig og en urolig aksje måles hver på sitt"),
            ),
        ),
        "bevegelse_pluss": Hjelpetekst("", "⟦B +1⟧ slo ut, og kursen steg", ((SIGNALBEREGNING, "def bevegelse("),)),
        "bevegelse_null": Hjelpetekst("", "⟦B 0⟧ innenfor det vanlige", ((SIGNALBEREGNING, "def bevegelse("),)),
        "bevegelse_minus": Hjelpetekst("", "⟦B -1⟧ slo ut, og kursen falt", ((SIGNALBEREGNING, "def bevegelse("),)),
        "interesse": Hjelpetekst(
            "Interesse:",
            # Story 8.42 (O11, gruppens svar 10.12 kl. 20:05): «det vanlige», som «Mørk strek: vanlig volum» i steg 15.
            f"volumet mot det vanlige de {volum} børsdagene før. Slår ut over "
            f"{faktor} ganger det vanlige. Volum har ingen retning i seg selv, så "
            f"⟦+1⟧ eller ⟦-1⟧ følger dagens kursendring.",
            ((PRD, "#### FR-701"), (SIGNALBEREGNING, "def interesse(")),
        ),
        "interesse_pluss": Hjelpetekst("", "⟦I +1⟧ slo ut en dag kursen steg", ((SIGNALBEREGNING, "def interesse("),)),
        "interesse_null": Hjelpetekst(
            "", "⟦I 0⟧ slo ikke ut, eller kursen var uendret", ((SIGNALBEREGNING, "def interesse("),)
        ),
        "interesse_minus": Hjelpetekst("", "⟦I -1⟧ slo ut en dag kursen falt", ((SIGNALBEREGNING, "def interesse("),)),
        # Story 8.20a (del E, spoersmaal 2 i 8.20): «Ga», «Målt mot» og summen
        # forklares i vinduet ved «Hvorfor signalet ble …». Teksten om
        # grensene og maalingen staar i docs/hjelp.md, «Hvordan ble grensene
        # valgt?», med hvorfor det er disse tre sjekkene.
        "sjekkene": Hjelpetekst(
            "Hvorfor signalet ble:",
            # Story 8.44 (AK47, steg 3, gruppens svar 12.12 kl. 19:25 på S1): kortere innledning.
            # Prikken står i docs/hjelp.md.
            f"{ANTALL_SJEKKER} sjekker, på kursnivå, endring og volum. "
            "«Ga» er ⟦+1⟧, ⟦0⟧ eller ⟦-1⟧, og «Målt mot» er tallet sjekken ble avgjort av. "
            "Sjekkene som slo ut, teller like mye i summen.",
            (
                (BEGRUNNELSER, "### Hvorfor akkurat disse tre sjekkene (FR-701)"),
                (PRD, "#### FR-706"),
                (AKSJE_MAL, '<span class="ga">Ga'),
                (AKSJE_MAL, '<p class="maalt">Målt mot'),
                (AKSJEDETALJ, "def bygg_skala("),
                (SIGNALBEREGNING, "def finn_styrke("),
            ),
        ),
        # Story 8.20a (del E): uten sjekker paa siden, naar signalet ikke
        # kunne regnes, sier vinduet ikke «Ga» og «Målt mot», men hvor mange
        # dager signalet trenger (gjennomgangen av 8.0b).
        "sjekkene_uten": Hjelpetekst(
            "Hvorfor signalet ble:",
            f"{ANTALL_SJEKKER} sjekker, hver på sin del av dataene: kursnivå, endring og volum. "
            f"Signalet trenger {dager} børsdager med kurser, og når det ikke kunne regnes, står grunnen "
            "under overskriften.",
            (
                (BEGRUNNELSER, "### Hvorfor akkurat disse tre sjekkene (FR-701)"),
                (PRD, "Signalet krever 51 børsdager"),
                (SIGNALBEREGNING, "def nodvendige_dager("),
                (AKSJE_MAL, '<p class="mangler">'),
            ),
        ),
        # Story 8.20a (del E): én tekst om grafen, med snittet bare naar det
        # vises. Navnene staar ved linjene, saa teksten sier dem ikke.
        # Story 8.39 (spørsmål 14): vinduet ved grafen har 60 ord med streken
        # og perioden før de grå merkene nevnes, så setningen om T, B og I står
        # bare i docs/hjelp.md, «Hva er båndet og søylene i kursgrafen?».
        # Story 8.42 (spørsmål 35): med «og splitt» ble vinduet 62 ord, så
        # «og» og «av» er tatt ut, og snittet heter som i raden for trenden.
        "grafen": Hjelpetekst(
            "Kursutvikling:",
            f"den tykke linja er kursen justert for utbytte og splitt, den tynne snittet de siste {ma} "
            "børsdagene, som trenden måler mot.",
            (
                (AKSJE_MAL, '"Kurs (justert)"'),
                (AKSJEDETALJ, "glidende_snitt(kurser, p.ma_vindu)"),
            ),
        ),
        "grafen_uten_snitt": Hjelpetekst(
            "Kursutvikling:",
            "den tykke linja er kursen justert for utbytte og splitt.",
            ((AKSJE_MAL, '"Kurs (justert)"'),),
        ),
        # Story 8.17a: periodevalget i oversikten, med søylene og linja.
        "perioden_oversikten": Hjelpetekst(
            "Periodene:",
            # Story 8.26 (tillegg 18, ønsket 11.11 kl. 22:09): høyst 50 ord, én ting per setning.
            # Story 8.42 (AK7): en dag valgt i datofeltet vises med en gang.
            # Story 8.44 (AK47, steg 3, gruppens svar 12.12 kl. 19:25 på S4): kortere innledning.
            "den første knappen viser siste børsdag, og de andre endringen fra første kurs i perioden til "
            "siste børsdag. En dag du velger i datofeltet, vises med en gang, med signalet som er lagret "
            "for den. Søylene følger valget.",
            (
                (PERIODER, "def startdag("),
                (PERIODER, "def foerste_kursdag("),
                (MARKEDSOVERSIKT, "def periodeendring("),
                (MARKEDSOVERSIKT, "def bygg_rad_for_dag("),
                (HOVEDINDEKS, "def soeylene_for("),
                (INDEX_MAL, "Periode for oversikten"),
            ),
        ),
        # Story 8.17b: «Sammenlign med» i Min liste (beslutningen 08.10 kl. 21:48),
        # «Sammenlign siste børsdag med» fra 8.20c (U101, spørsmål 19 i 8.20).
        "sammenlign_med": Hjelpetekst(
            "Sammenlign siste børsdag med:",
            # Story 8.26 (tillegg 18, ønsket 11.11 kl. 22:09): høyst 50 ord, én ting per setning.
            # Story 8.44 (AK47, steg 3, gruppens svar 12.12 kl. 19:25 på S2): kortere innledning.
            "øverst i hver rad står siste børsdag. Velger du en periode eller en dag, står en linje under "
            "med sluttkursen den dagen, endringen derfra til siste børsdag og signalet som er lagret. "
            "⟦3 av 3⟧ gjelder siste børsdag.",
            (
                (MARKEDSOVERSIKT, "def bygg_sammenligning("),
                (APP, "def _periodestart("),
                (INDEX_MAL, '"Sammenlign siste børsdag med"'),
            ),
        ),
        # Story 8.17b: periodevalget i børsometeret (gruppens svar 23.10 kl. 12:35, b).
        "perioden_boersometeret": Hjelpetekst(
            "Periodene:",
            # Story 8.20b (U95): teksten fra utkastet i spesifikasjonen for 8.20.
            # Gjennomgangen (BH16): hvor perioden slutter, og at snittet følger den.
            # Story 8.26 (tillegg 18, ønsket 11.11 kl. 22:09): høyst 50 ord, én ting per setning.
            # Story 8.42 (AK7): en dag valgt i datofeltet vises med en gang.
            # Story 8.44 (gruppens svar 13.12 kl. 11:30): setningen om rammen er
            # tatt ut, fordi vinduet «Periodene» ellers fikk over 60 ord. Rammen
            # forklares i «Slik leser du børsometeret».
            "den første knappen viser siste børsdag, de andre endringen i perioden, i fargen og "
            "snittet, og en dag i feltet vises med en gang. Ved en periode er rutene "
            "like store.",
            (
                (BOERSOMETER, "def vekt("),
                (MARKEDSOVERSIKT, "def periodeendring("),
                (APP, "def _periodestart("),
                (PERIODE_MAL, 'class="periodevalg"'),
            ),
        ),
        # Story 8.16: periodene i kursgrafen og regelen for startdagen.
        # Story 8.20a (del E): regelen for startdagen staar i docs/hjelp.md,
        # «Hva gjør knappene over hovedindeksen?», og vinduet sier streken,
        # knappene og datoen.
        "perioden": Hjelpetekst(
            "",
            # Gjennomgangen av 8.20a (ECH5): streken staar for seg. At en dag viser
            # signalet som er lagret for den, staar i docs/hjelp.md (BH1).
            # Story 8.42 (AK7): en dag i datofeltet viser hele siden med en gang.
            "Knappene velger hvor langt tilbake grafen går, og en dag i datofeltet viser hele siden med en gang.",
            (
                (PERIODER, "def startdag("),
                (PERIODE_MAL, 'class="periodevalg"'),
                (AKSJE_MAL, 'class="dagstrek"'),
                # Story 8.16b: hele siden viser dagen, med merket øverst.
                (AKSJE_MAL, 'class="tidligere-dag"'),
            ),
        ),
        # Gjennomgangen av 8.20a (ECH5): streken med datoen, bare naar grafen
        # har den, det vil si ved den foerste knappen og en valgt dag.
        "streken": Hjelpetekst(
            "",
            "Streken med datoen er dagen siden viser.",
            ((AKSJE_MAL, 'class="dagstrek"'), (AKSJE_MAL, 'class="daglapp"')),
        ),
        # Story 2.9c: hovedindeksen som stiplet linje i kursgrafen.
        # Story 8.20a (del E): én setning. Resten staar under grafen.
        "indekslinja": Hjelpetekst(
            "",
            # Gjennomgangen av 8.20a (BH1): forbeholdet fra den lange teksten staar i
            # docs/hjelp.md, fordi vinduet har 60 ord.
            "Den stiplede er hovedindeksen, regnet om så den starter på aksjens kurs.",
            (
                (GRAF, "def indeksverdier("),
                (GRAF, "start.kurs * indeks[p.dato] / indeks[start.dato]"),
                (AKSJE_MAL, 'class="indekslinje"'),
            ),
        ),
        # Story 10.9, del D (spoersmaal 10, svaret 07.11 kl. 08:58): hjelpen
        # ved rammen «Signalet forklart» sier bare hva teksten er, hva
        # modellen fikk, og at tallene er sjekket, i hoeyst 60 ord med
        # tittelen (svaret 06.11 kl. 23:07). Resten staar i docs/hjelp.md.
        # Erstatter «kort fortalt» fra svaret 04.11 kl. 22:23, 3.
        "signalet_forklart": Hjelpetekst(
            "",
            # Story 8.26 (tillegg 18, ønsket 11.11 kl. 22:09): høyst 50 ord, én ting per setning.
            "Først skriver appen hvor lenge signalet har vært slik, og hva hovedindeksen, bransjen og lista "
            "gjorde samme dag. Med KI på kommer en tekst fra en språkmodell, merket «Laget av KI», som "
            "bare fikk det appen har regnet ut, aldri kurser, prosenter eller volumer. Tall med prikket strek er sjekket.",
            (
                (DAGENE, "def setning_om_dagene("),
                (DAGENE, "def setning_om_samme_dag("),
                (KI_GRUNNLAG, "def ki_grunnlag("),
                (KI_GRUNNLAG, "kurser, volumer, prosenter eller forholdstall, og ingen maalinger"),
                (KI_GRUNNLAG, 'ANTALLENE = ("styrke",)'),
                (MOENSTRENE, "def lag_moenstrene("),
                (KI_VISNING, "def prikkede_tall("),
                (KI_KONTROLL, "def kontroller("),
                (AKSJE_MAL, "Laget av KI."),
            ),
        ),
        # Story 2.12 (utdraget 08.11 §1): hjelpen ved «Dine egne aksjer», med
        # ordene fra utdraget i tre setninger (story 8.0c).
        # Story 8.26 (gruppens svar 11.11 kl. 20:28, tillegg 12): steg 2 og 3 i
        # «Din egen liste» som på tavla, med det som sto i kortene, bak «?».
        "bytt_noekkel": Hjelpetekst(
            # Gjennomgangen (BH6, ECH5): uten tittel, fordi vinduet heter det.
            "",
            "Slett det som står etter EODHD_API_KEY= i fila .env i mappa til appen. Neste gang den ekte "
            "versjonen startes med startskriptet, spør det etter nøkkelen og lagrer den nye.",
            (("start/start.ps1", "EODHD_API_KEY"), ("start/start.sh", "EODHD_API_KEY")),
        ),
        "bytt_noekkel_docker": Hjelpetekst(
            "",
            "Med Docker, eller uten startskriptet, skriver du den nye nøkkelen etter EODHD_API_KEY= selv og "
            # Story 8.44 (AK47, gruppens svar 12.12 kl. 19:15): webserveren leser
            # aldri nøkkelen (AD-10).
            "starter appen på nytt. Siden har ikke noe felt for nøkkelen, fordi appen aldri viser eller lagrer "
            "nøkkelen på siden.",
            ((APP, "AD-10"),),
        ),
        "kallene_lista": Hjelpetekst(
            "Kallene:",
            # Story 8.38 (AK53, spørsmål 39): kallene som er igjen, går først til
            # nye forsøk og så til målingen av omsetningen (omsetning.py).
            f"hver aksje bruker {KALL_PER_AKSJE} av de {KVOTE} kallene i døgnet hos EODHD, og hovedindeksen "
            f"{INDEKSKALL}. Resten går først til et nytt forsøk hvis noe feiler, og så til å måle omsetningen "
            "for andre aksjer, så «Følg en aksje» kan vise den.",
            (
                (VALG, "KVOTE = 20"),
                (VALG, "INDEKSKALL = 1"),
                (VALG, "KALL_PER_AKSJE = 1"),
                ("src/omsetning.py", "Hentingen og nye forsoek faar kallene foerst"),
            ),
        ),
        "ferdige_lister_kort": Hjelpetekst(
            "De ferdige listene:",
            # Story 8.28: setningen gjelder også «De 15 mest omsatte» på hele børsen.
            "velger du en liste, ser du den før noe byttes, og ved neste henting byttes lista di ut med de "
            "mest omsatte aksjene på børsen eller i bransjen.",
            ((FERDIGE_LISTER, "def lister("),),
        ),
        "dine_egne_aksjer": Hjelpetekst(
            "",
            # Story 8.26 (tillegg 18, ønsket 11.11 kl. 22:09): høyst 50 ord, én ting per setning.
            # Story 8.42 (O16, spørsmål 16, gruppens svar 10.12 kl. 20:05): setningen fra svaret 10.12
            # kl. 15:36, og taket og grensen fra valg.py.
            f"Appen følger opptil {valg.TAK} aksjer. «Følg» gir stjerne og merket «Egen», og aksjen hentes "
            "ved neste henting om kvelden og bruker da 1 kall om dagen. "
            f"Under {_grense_mnok()} MNOK om dagen merkes «Utenfor målingen»: "
            f"{valg.UTENFOR_FORKLART[0].lower()}{valg.UTENFOR_FORKLART[1:]}",
            (
                (VALG, "TAK = 18"),
                (VALG, "GRENSE_MNOK = 32.0"),
                (VALG, "def utenfor_maalingen("),
                (VALG, "def ta_i_bruk("),
            ),
        ),
        # Story 8.44 (AK47, gruppens svar 12.12 kl. 19:15): en egen aksje som
        # ikke er målt ennå, merkes også (egne_utenfor). Egen tekst, fordi
        # dine_egne_aksjer alt har tre setninger (8.0c) og 48 ord.
        "ikke_maalt_egne": Hjelpetekst(
            "",
            "En aksje som ikke er målt ennå, merkes også «Utenfor målingen», til omsetningen er målt.",
            (
                (FERDIGE_LISTER, "def egne_utenfor("),
                (FERDIGE_LISTER, "def omsetningen("),
                (VALG, "def utenfor_maalingen("),
            ),
        ),
        # Story 8.22: hjelpen ved «Følg en aksje», med lista, sorteringen og
        # merkene, i tre setninger (story 8.0c). Tillegg 3 (svarene 10.11 kl.
        # 22:44): sorteringen i stedet for forslagene, og at den ikke er en
        # rangering etter kursen (NFR-06).
        "foelg_en_aksje": Hjelpetekst(
            "",
            # Story 8.26 (tillegg 18, ønsket 11.11 kl. 22:09): høyst 50 ord, én ting per setning.
            # Story 8.38 (AK54, tillegget kl. 21:10, spørsmål 40, gruppens svar
            # 09.12 kl. 22:47): en aksje som ikke er målt, står i egen tekst
            # (ikke_maalt_folg), likt med lista, siden for én aksje og steg 29.
            "Lista har aksjene på Oslo Børs appen ikke følger ennå, med en bransje appen kjenner. "
            "«Mest omsatt først» ordner etter omsetningen de 3 siste månedene, ikke etter signalet. "
            # Gjennomgangen av 8.38 (AKF11, ECH14): grensen fra valg.GRENSE_MNOK.
            # Story 8.44 (AK47, gruppens svar 12.12 kl. 19:15): nivåene fra
            # 8.43, med tallene fra nivaagrensene() og uten «(kan følges)», så
            # teksten og omsetningsnivaa_folg til sammen er høyst 50 ord
            # (8.43, spørsmål 11).
            f"Aksjene i «{nedre}–{grense} MNOK» og «Under {nedre} MNOK» merkes «Utenfor målingen».",
            (
                (FERDIGE_LISTER, "def foelgbare("),
                (FERDIGE_LISTER, "def sorter("),
                (FERDIGE_LISTER, "def bransjen("),
                (FERDIGE_LISTER, "def nivaagrensene("),
                (VALG, "GRENSE_MNOK = 32.0"),
                (VALG, "NIVAAGRENSE_MNOK = 10.0"),
            ),
        ),
        # Story 8.43 (AK9, spørsmål 11, gruppens svar 11.12 kl. 12:15): setningen
        # om nivåene, etter setningen om «Utenfor målingen». Egen tekst, fordi
        # foelg_en_aksje alt har tre setninger (8.0c), som ikke_maalt_folg.
        "omsetningsnivaa_folg": Hjelpetekst(
            "",
            # Gruppens svar 12.12 kl. 12:55 på BL11: med grensen fra GRENSE_MNOK, som linja på siden.
            f"Nivåene under {_grense_mnok()} MNOK sier bare hvor mye aksjen omsettes.",
            (
                (FERDIGE_LISTER, "def omsetningsgruppe("),
                (VALG, "NIVAAGRENSE_MNOK = 10.0"),
                (VALG, "GRENSE_MNOK = 32.0"),
            ),
        ),
        # Story 8.38 (AK54, spørsmål 40, gruppens svar 09.12 kl. 22:47): i lista
        # står «ikke målt ennå», og merket kommer når aksjen følges
        # (Foelgbar.utenfor og valg.utenfor_maalingen).
        # Story 8.44 (AK46, gruppens svar 12.12 kl. 19:00): «til omsetningen
        # er målt», som linja på siden (folg.html): når kursene er hentet,
        # regnes omsetningen av dem (ferdige_lister.omsetningen), og merket
        # følger den (egne_utenfor).
        "ikke_maalt_folg": Hjelpetekst(
            "",
            # Story 8.44 (AK47): med navnet på nivået, som på siden.
            f"En aksje i «{nivaa[ferdige_lister.IKKE_MAALT]}» merkes «Utenfor målingen» når den følges, "
            "til omsetningen er målt.",
            (
                (FERDIGE_LISTER, "def utenfor(self) -> bool:"),
                (VALG, "def utenfor_maalingen("),
                (FERDIGE_LISTER, "def egne_utenfor("),
                (FERDIGE_LISTER, "def omsetningen("),
            ),
        ),
        # Story 8.44 (AK46, gruppens svar 12.12 kl. 19:00): en aksje som er ny
        # på børsen eller tas av den. Egen tekst, fordi foelg_en_aksje alt har
        # tre setninger (8.0c). Tallet er nodvendige_dager(). En aksje med
        # kurser som ikke får nye, står i tabellen med sin siste dag og telles
        # som «mangler kurs» (markedsoversikt.maalte_aksjer); bare en aksje uten
        # en eneste kurs tas ut av seg selv (valg.uten_rader).
        "ny_paa_boersen_folg": Hjelpetekst(
            "",
            f"En aksje som er ny på børsen, får signal først når den har {_vis(nodvendige_dager(), 'heltall')} "
            "børsdager med kurser. En aksje som tas av børsen, får ingen nye kurser og blir stående med siste dag.",
            (
                (SIGNALBEREGNING, "def nodvendige_dager("),
                (MARKEDSOVERSIKT, "def maalte_aksjer("),
                (VALG, "def uten_rader("),
            ),
        ),
        # Story 8.38 (AK14, del 1): hjelpen ved overskriften på Innstillinger.
        "innstillinger": Hjelpetekst(
            "",
            "Et trykk på en bryter slår valget av eller på med en gang, og gjelder alle sidene. "
            "Valgene endrer ikke signalet.",
            ((APP, "def innstillinger_side("), (APP, "def lagre_innstilling(")),
        ),
        # Story 8.38 (AK51, tillegg 2, spørsmål 36): datoen er datoen i navnet på
        # fila lista leses fra (boerslista.LISTEFIL), ikke skrevet inn.
        "boerslista": Hjelpetekst(
            "",
            # Story 8.44 (AK47, gruppens svar 12.12 kl. 19:15): lista leses bare
            # med --les-boerslista, aldri av kveldshentingen.
            f"Lista over Oslo Børs er fra {boerslista_dato():%d.%m.%Y}. "
            "Lista leses ikke på nytt av seg selv, så nyere aksjer er ikke med.",
            (
                ("src/boerslista.py", "LISTEFIL = PROSJEKTROT"),
                ("src/fetch_prices.py", "omsetning.LISTEFIL"),
                ("src/fetch_prices.py", "if argumenter.les_boerslista:"),
            ),
        ),
        # Story 10.6 (utdraget 08.11 §3): hjelpen ved «Børsdagen kort
        # fortalt», med ordene fra utdraget i tre setninger, fordi hver
        # hjelpetekst har hoeyst tre (story 8.0c). Utdraget har fem.
        "boersdagen_kort_fortalt": Hjelpetekst(
            "",
            # Story 8.26 (tillegg 18, ønsket 11.11 kl. 22:09): høyst 50 ord, én ting per setning.
            # Setningen fra «Modellen fikk» til «nyheter.» står ordrett i docs/hjelp.md (test_ki_dagen).
            # Story 10.11 (spørsmål 4): «bransjene med minst to aksjer», og fortsatt 50 ord.
            "Et kort sammendrag av børsdagen, skrevet av en språkmodell (KI). "
            "Modellen fikk bare det appen regnet ut: hovedindeksen, aksjene som skilte seg ut og bransjene "
            # Ordene fra utdraget 08.11 §3; linja om Min liste sier selv «Skrevet av appen».
            "med minst to aksjer, ingen kurser eller nyheter. Teksten sjekkes først: tall med prikket strek "
            "står i det modellen fikk, og den gir ikke råd.",
            (
                (DAGSGRUNNLAG, "def dagsgrunnlag("),
                (DAGSGRUNNLAG, "Ingen kurs, prosent, volum eller forholdstall"),
                (KI_DAGEN, "def kontroller_dagen("),
                (KI_VISNING, "def bygg_dagsvisning("),
                (KI_VISNING, "def prikkede_tall("),
            ),
        ),
        # Story 8.38 (AK24, spørsmål 17): del 2 ordrett. At det ikke er målt
        # om sjekkene sier noe om kursen videre, står i docs/hjelp.md.
        "ikke_raad": Hjelpetekst(
            "",
            "Signalet er ikke en spådom og ikke et råd om å kjøpe eller selge.",
            (
                (PRD, "### NFR-06 — Løsningen gir ikke investeringsråd"),
                (BEGRUNNELSER, "Om de sier noe om kursen videre, er ikke målt (FR-703)."),
            ),
        ),
    }
    # Story 8.38: styrkene i merkene får ringen fra terskelen i p.
    return {n: replace(t, terskel=p.terskel) for n, t in tekster.items()}


class Hjelp:
    """Oppslaget malene bruker: hjelp.tekst("trend").

    En metode og ikke hjelp["trend"], fordi Jinja gjoer en manglende noekkel i
    [] om til en tom verdi. Her feiler siden i stedet, saa en test ser det.
    """

    def __init__(self, tekster: dict[str, Hjelpetekst]):
        self._tekster = dict(tekster)

    def rader(self, prefiks: str) -> list[str]:
        """Story 8.38: nøklene som begynner med prefiks, i rekkefølgen i
        hjelpetekster(), som radene for styrken og for hver sjekk."""
        return [n for n in self._tekster if n.startswith(prefiks)]

    def tekst(self, noekkel: str) -> Hjelpetekst:
        try:
            return self._tekster[noekkel]
        except KeyError:
            raise KeyError(f"Ingen hjelpetekst med nøkkelen {noekkel!r} i hjelpetekster.py") from None


# Story 8.35 (gruppens svar 07.12 kl. 20:55, spørsmål 2): i demoen er teksten
# om dagen og noen av tekstene om en aksje skrevet for hånd, så hjelpen får
# denne setningen der. Bare i demoen.
# Gruppens svar 07.12 kl. 23:17 (spørsmål 12 i spesifikasjonen): hjelpen bak
# «?» ved «Signalet forklart» har den også i demoen (aksje.html), med et
# unntak fra grensen på 60 ord for det vinduet i demoen; med setningen har
# det 64. Story 8.37c: omvisningen er skrevet på nytt (omvisning.py) og
# bruker den ikke.
DEMO_FOR_HAAND = "I demoen er noen av tekstene skrevet for hånd, og merket slik."
