"""Story 9.12: ingen råd i det appen viser (NFR-06, punkt 26 i §8 i PRD-en).

Én test går gjennom alle malene, hjelpetekstene, omvisningen og tekstene i
hjelp.js etter ordene i rådlista i FR-603, den samme lista kontrollen av
KI-tekstene bruker (RAAD i src/ki_kontroll.py). Forslaget i 4.2 i
tilbakemeldingen fra faglærer 12.11, etter gruppens svar 12.11 kl. 20:04.

Én slags treff er lov, og grunnen står ved unntaket: en setning som sier at
noe ikke er et råd («ikke et råd», «sier ikke om du bør kjøpe eller selge»),
fordi den sier det motsatte av et råd (NFR-06, FR-108).

Story 8.37a (gruppens svar 05.12 kl. 15:54 og 07.12 kl. 10:49): unntaket for
ordene ved kjøp og salg ved et notat er tatt bort med knappene, så «kjøp» og
«salg» står bare der en side sier at noe ikke er et råd.

Story 8.37b (gruppens svar 07.12 kl. 10:49, G2 i spesifikasjonen): knappen ved
skrivefeltet heter «Lagre og følg med», og «følg med» står på rådlista (story
10.10). Knappen gir aksjen stjerne i Min liste og er ikke noe appen anbefaler.
Unntaket gjelder bare hele knappenavnet, og er ført som spørsmål 29 til
gruppen i spesifikasjonen for 8.37.

Kode i malene ({% %}, navn i {{ }}) og kommentarer er ikke tekst brukeren ser,
og regnes ikke med. Strengene i {{ }} er det.
"""

import dataclasses
import re
from pathlib import Path

from hjelpetekster import hjelpetekster
from ki_kontroll import _RAAD
from omvisning import omvisningen

ROT = Path(__file__).resolve().parent.parent
MALENE = ROT / "src" / "templates"
HJELP_JS = ROT / "src" / "static" / "hjelp.js"

# Unntaket: setninger som sier at noe ikke er et råd. Ordet «ikke» står foran
# treffet i samme setning.
IKKE_FORAN = re.compile(r"\bikke\b", re.IGNORECASE)
# Unntak 2 (story 8.37b): knappenavnet gruppen har gitt. Uttrykket må dekke
# hele treffet, så «følg med» ellers fortsatt stoppes.
# Gjennomgangen 08.12 (TH2): unntaket gjelder bare navnet på en knapp, altså
# hele innholdet i <button>…</button> eller verdien på en knapp. Samme streng
# i løpende tekst stoppes.
KNAPPENAVN = ("Lagre og følg med",)
_NAVNENE = "|".join(re.escape(k) for k in KNAPPENAVN)
# Story 8.37c (gruppens svar 08.12 kl. 22:20): også knappen tegnet som merke i
# omvisningen (omvisning.knapp), med det samme navnet.
_KNAPPENAVN = re.compile(
    rf"<button\b[^<>]*>\s*({_NAVNENE})\s*</button>"
    rf'|<span class="omvisning-knapp">\s*({_NAVNENE})\s*</span>'
    rf'|<input\b(?=[^<>]*\btype="(?:submit|button)")[^<>]*\bvalue="({_NAVNENE})"[^<>]*>'
    # Story 8.44 (AK7, gruppens ord fra beskjeden 11.12 kl. 18:10): navnet på
    # knappen i linja under knappene, som sier hva knappen gjør. Gjennomgangen
    # 13.12 (BL13): i «…», som ellers i appen, og bare foran «lagrer notatet»,
    # så «Trykk «Lagre og følg med».» fortsatt stoppes.
    rf"|«({_NAVNENE})»(?= lagrer notatet)"
)
# En streng i «"…"» eller «'…'» i {{ }} i en mal.
STRENG = re.compile(r"\"([^\"]*)\"|'([^']*)'")
_SETNINGSSLUTT = re.compile(r"[.!?:]\s|<[^>]*>|\n\s*\n")


def _synlig_i_malen(tekst: str) -> str:
    """Teksten i en mal uten kommentarer og kode. Strengene i {{ }} står."""
    tekst = re.sub(r"\{#.*?#\}", " ", tekst, flags=re.S)
    tekst = re.sub(r"<!--.*?-->", " ", tekst, flags=re.S)
    tekst = re.sub(r"\{%.*?%\}", " ", tekst, flags=re.S)

    def strengene(m: re.Match) -> str:
        return " " + " ".join(a or b for a, b in STRENG.findall(m.group(0))) + " "

    return re.sub(r"\{\{.*?\}\}", strengene, tekst, flags=re.S)


def _strengene_i_js(tekst: str) -> str:
    """Bare strengene i hjelp.js, uten kommentarer og kode."""
    tekst = re.sub(r"/\*.*?\*/", " ", tekst, flags=re.S)
    tekst = re.sub(r"(?m)^\s*//.*$", " ", tekst)
    return "\n".join(a or b or c for a, b, c in re.findall(r'"([^"\n]*)"|\'([^\'\n]*)\'|`([^`]*)`', tekst))


def _tekster(obj, sti: str):
    if isinstance(obj, str):
        yield sti, obj
    elif dataclasses.is_dataclass(obj):
        for felt in dataclasses.fields(obj):
            if felt.name != "kilder":
                yield from _tekster(getattr(obj, felt.name), f"{sti}.{felt.name}")
    elif isinstance(obj, dict):
        for noekkel, verdi in obj.items():
            yield from _tekster(verdi, f"{sti}[{noekkel}]")
    elif isinstance(obj, (list, tuple)):
        for i, verdi in enumerate(obj):
            yield from _tekster(verdi, f"{sti}[{i}]")


def alle_tekstene() -> list[tuple[str, str]]:
    """Hver tekst brukeren kan se, med hvor den står."""
    ut = list(_tekster(hjelpetekster(), "hjelpetekster"))
    # Story 8.37c: stegene med teksten for hver side, i demoen og i den ekte.
    for side in ("oversikt", "aksje", "investorside", "boersometer", "min_liste", "folg", "innstillinger"):
        for demo in (True, False):
            ut += _tekster(omvisningen(side=side, demo=demo), f"omvisningen[{side}]")
    for mal in sorted(MALENE.glob("*.html")):
        ut.append((f"templates/{mal.name}", _synlig_i_malen(mal.read_text(encoding="utf-8"))))
    ut.append(("static/hjelp.js", _strengene_i_js(HJELP_JS.read_text(encoding="utf-8"))))
    return ut


def _setningen_foer(tekst: str, start: int) -> str:
    """Setningen fram til treffet."""
    slutter = [m.end() for m in _SETNINGSSLUTT.finditer(tekst, 0, start)]
    return tekst[(slutter[-1] if slutter else 0) : start]


def raadene(tekst: str) -> list[str]:
    """Treffene fra rådlista som ikke står i en setning med unntaket, og
    ikke er knappenavnet i KNAPPENAVN."""
    ut = []
    knapper = [m.span(m.lastindex) for m in _KNAPPENAVN.finditer(tekst)]
    for treff in _RAAD.finditer(tekst):
        if IKKE_FORAN.search(_setningen_foer(tekst, treff.start())):
            continue
        if any(a <= treff.start() and treff.end() <= b for a, b in knapper):
            continue
        ut.append(" ".join(tekst[max(0, treff.start() - 50) : treff.end() + 30].split()))
    return ut


def test_ingen_raad_i_det_appen_viser():
    """NFR-06. Ville feilet hvis en mal, en hjelpetekst, omvisningen eller
    hjelp.js hadde et ord fra rådlista i FR-603 som verken står i en setning
    som sier at noe ikke er et råd."""
    funn = [(sti, r) for sti, tekst in alle_tekstene() for r in raadene(tekst)]
    assert funn == []


def test_alle_malene_og_omvisningen_er_med():
    """Ville feilet hvis testen over ikke leste alle malene, eller
    omvisningen og hjelpetekstene var tomme, så den besto uten å se noe."""
    stiene = {sti for sti, _ in alle_tekstene()}
    assert {f"templates/{m.name}" for m in MALENE.glob("*.html")} <= stiene
    assert any(s.startswith("omvisningen") for s in stiene)
    # Story 8.37c: teksten i stegene på oversikten og aksjesiden er med.
    assert any(s.startswith("omvisningen[oversikt]") and s.endswith("[html]") for s in stiene)
    assert any(s.startswith("omvisningen[aksje]") and s.endswith("[html]") for s in stiene)
    assert sum(s.startswith("hjelpetekster") for s in stiene) > 20


def test_et_raad_stoppes_og_unntakene_er_smale():
    """Ville feilet hvis et ekte råd slapp gjennom, eller unntaket var så
    vidt at «bør» eller «anbefal» utenfor en nektende setning ble godtatt.
    Story 8.37a: «Noter et tenkt kjøp» er ikke lenger et unntak."""
    assert raadene("<p>Du bør kjøpe aksjen nå.</p>")
    assert raadene("<p>Vi anbefaler EQNR.</p>")
    assert raadene("<p>Aksjen er ikke dyr. Behold den.</p>")
    assert raadene("<p>Selg før kjøpet.</p>")
    assert raadene("<p>Signalet er ikke et råd.</p>") == []
    assert raadene("<p>Noter et tenkt kjøp</p>")
    assert raadene("<p>Sier ikke om du bør kjøpe eller selge.</p>") == []
    # Story 8.37b: bare hele knappenavnet er unntatt, ikke «følg med» ellers.
    assert raadene("<button>Lagre og følg med</button>") == []
    assert raadene("<p>Følg med på aksjen.</p>")
    assert raadene('<button type="submit" name="foelg" value="1">\n  Lagre og følg med </button>') == []
    assert raadene('<input type="submit" name="foelg" value="Lagre og følg med">') == []
    # Gjennomgangen 08.12 (TH2): unntaket er bundet til knappen. Setningen
    # under har ikke noe annet rådord, så den stoppes bare av «følg med».
    assert len(raadene("<p>Lagre og følg med på aksjen.</p>")) == 1
    assert raadene("<p>Lagre og følg med</p>")
    assert raadene("<p>Trykk «Lagre og følg med».</p>")
    assert raadene("Lagre og følg med")
    assert raadene("<button>Lagre og følg med på aksjen</button>")
    assert raadene("<button>Følg med</button>")
    assert raadene('<input type="text" value="Lagre og følg med">')
    assert raadene('<a href="/" title="Lagre og følg med">Min liste</a>')
    # Story 8.37c (gruppens svar 08.12 kl. 22:20): knappen tegnet som merke i
    # omvisningen er unntatt, men ikke en annen span med de samme ordene.
    assert raadene('<span class="omvisning-knapp">Lagre og følg med</span>') == []
    assert raadene('<span class="merket">Lagre og følg med</span>')
    assert raadene("<button>lagre og følg med</button>")
    # Story 8.44 (AK7): navnet i «…» foran «lagrer notatet» er unntatt, men
    # ikke ordene uten dem, og ikke “…” (BL13).
    assert raadene("«Lagre og følg med» lagrer notatet.") == []
    assert raadene("“Lagre og følg med” lagrer notatet.")
    assert raadene("Lagre og følg med lagrer notatet.")


def test_knappenavnet_brukes():
    """Ville feilet hvis knappenavnet i KNAPPENAVN ikke lenger fantes i noe
    appen viser, så unntaket sto igjen uten grunn."""
    alt = " ".join(tekst for _, tekst in alle_tekstene())
    paa_en_knapp = {m.group(m.lastindex) for m in _KNAPPENAVN.finditer(alt)}
    assert [k for k in KNAPPENAVN if k not in paa_en_knapp] == []
