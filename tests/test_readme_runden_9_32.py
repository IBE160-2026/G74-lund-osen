"""Story 9.32: README-runden etter 9.31 (gruppens svar 04.12 kl. 18:42–18:48,
spesifikasjonen spec-9-32-readme-runden.md).

Testene leser bare README-en. Radene i tabellen og punktene under «Status»
er låst med avtrykk av linjene slik de sto på 16b5fb47, før storyen, så ingen
rad og ingen punkter kan skrives om uten at en test feiler.
"""

import hashlib
import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
LINJA = "**Demoen og den ekte versjonen:**"
HODET = "| | Demoen | Den ekte versjonen |\n|---|---|---|\n"
# Gruppens svar 12.12 kl. 12:45 (rådet anbefalte det): én samlet tabell, uten
# knappen «Vis alle forskjellene». Radene som sto synlige, og radene bak knappen,
# står i samme rekkefølge som før.
KNAPPEN_FOER = "Vis alle forskjellene"

# Første celle og de 16 første tegnene av sha256 av hele raden på 16b5fb47.
RADENE = (
    # Story 8.38 (AK16, spørsmål 15): «Demoversjon», ikke «Eksempeltall», som stripa.
    ("Kurser", "f8a5d7fe35b905e0"),
    ("Trenger", "72411dfbec7605c6"),
    # Gruppens svar 12.12 kl. 12:45 (rådet anbefalte det): i demoen er de fleste laget
    # med Gemma og noen skrevet for hånd, og i den ekte versjonen sier siden hvorfor når
    # kontrollen stopper en tekst (8.44 for «Børsdagen kort fortalt»). Var f8eac204b045866d.
    ("KI-tekst", "9ea9ea8cd3fab317"),
    # Gruppens svar 12.12 kl. 12:45, steg 2: ny rad. Lenken fra aksjesiden i demoen
    # kommer med 8.44.
    ("KI-tekst for tidligere dager", "f3340166c3edf585"),
    # Gruppens svar 12.12 kl. 12:52, steg 3: begge oppførslene med bonuskvoten, som
    # fetch_prices.py gjør. Var 1e5c8ccfae0c44f8.
    ("Klar", "15fa894cd5322fb8"),
    ("Dagen", "5d1f3e721e655979"),
    # Story 8.38 (AK20): «Venter på hentingen etter kl. 22», som den gule boksen.
    ("Endringer i lista", "84d03bd426dd965f"),
    # Gruppens svar 12.12 kl. 12:45, steg 2: to nye rader.
    ("«Følg en aksje»", "a6fbacde94ef9d03"),
    ("Nivåene for omsetning", "ce34152933e2f784"),
    ("Notatene", "1855c16897a25d97"),
    # Story 8.37c: raden sier ikke lenger at omvisningen nevner linja.
    ("Neste henting", "b798118ea9239a09"),
    ("Investorsiden", "80626ccb63ad7ded"),
    ("«Åpne eodhd.com»", "2df8135205836ed3"),
)
# Punktene under «Status» på 16b5fb47, på samme måte.
PUNKTENE = {
    "Ferdig": (
        "324cb5a34a8485a3",
        "5449658bb38842da",
        "2b585c0bde13c85e",
        "980fd233ae697f15",
        "c4b085184f63a0fa",
        "60d6884172071efa",
        "a0f8a6b6f58d7ce4",
        "c7357866a6057491",
    ),
    "Ekstra, ferdig": (
        # Gruppens svar 12.12 kl. 12:40 (rådet anbefalte det): lista er oppdatert med det
        # som er ferdig utover briefen siden. Punktet om målingen har de tre nivåene for
        # omsetning på «Følg en aksje». Var b29c779d729d2a3d.
        "37672a89d5f18b78",
        # Story 8.37a: punktet om notatene, uten «med tenkte kjøp og salg», som er tatt bort.
        "baf431fbd402bab2",
        "1bf2d13a3d5aa223",
        "9969e08027064c1a",
        # Story 8.37c: punktet om omvisningen.
        "1c9dff523b3f0487",
        "2d1cdeaf4ff58c38",
        "bd4cc416254b86f2",
        # Gruppens svar 12.12 kl. 12:40: med sidene på smal skjerm, som briefen
        # holder utenfor v1 («mobiltilpasning»). Var 97e97de9cac42df2.
        "8f7ee23c94066532",
    ),
    "Neste i v1": ("60060e88574a6ed7",),
}
MOBIL = "Mobil kommer kanskje senere"


def _readme() -> str:
    return (ROT / "README.md").read_text(encoding="utf-8")


def _avtrykk(linje: str) -> str:
    return hashlib.sha256(linje.encode("utf-8")).hexdigest()[:16]


def _rader(tabell: str) -> list[tuple[str, str]]:
    """Første celle og avtrykket for hver rad i en tabell, uten hodet."""
    assert tabell.startswith(HODET), tabell[:80]
    linjene = tabell[len(HODET) :].splitlines()
    assert all(linje.startswith("| ") and linje.endswith(" |") for linje in linjene), linjene
    return [(linje.split("|")[1].strip(), _avtrykk(linje)) for linje in linjene]


def _tabelldelen() -> str:
    """Fra linja «Demoen og den ekte versjonen:» til «Kom i gang»."""
    return _readme().split(f"\n{LINJA}\n\n", 1)[1].split('\n<a name="kom-i-gang"></a>', 1)[0]


def _status() -> str:
    return _readme().split("\n## Status\n", 1)[1].split("\n## ", 1)[0]


def _knappene(tekst: str) -> list[tuple[str, str]]:
    return re.findall(r"^<details>\n<summary>([^\n]+)</summary>\n\n(.*?)\n\n</details>$", tekst, re.M | re.S)


def _til_faglaerer() -> list[str]:
    # Story 9.34 (gruppens svar 09.12 kl. 20:50): «Til faglærer» har fire
    # avsnitt med tomme linjer mellom, så blokka går til bildet under.
    return _readme().split("Til faglærer:\n", 1)[1].split("\n![", 1)[0].splitlines()


# --- Tabellen ------------------------------------------------------------------


def test_tabellen_er_en_tabell_rett_under_linja():
    """Gruppens svar 12.12 kl. 12:45 (rådet anbefalte det): én samlet tabell
    rett under linja, uten knappen «Vis alle forskjellene». Ville feilet hvis
    knappen sto igjen, en rad manglet, sto i en annen rekkefølge eller var
    skrevet om."""
    tabelldelen = _tabelldelen()
    assert "<details>" not in tabelldelen and KNAPPEN_FOER not in _readme()
    assert _rader(tabelldelen.strip("\n") + "\n") == list(RADENE)


def test_ingen_rad_staar_to_ganger_og_ingen_er_borte():
    """Alle radene står én gang i README-en, ordrett som før."""
    readme = _readme()
    radene = [linje for linje in readme.splitlines() if linje.startswith("| ") and not linje.startswith("| |")]
    i_tabelldelen = [linje for linje in _tabelldelen().splitlines() if linje in radene]
    assert sorted(_avtrykk(linje) for linje in i_tabelldelen) == sorted(a for _, a in RADENE)
    assert len(set(i_tabelldelen)) == len(i_tabelldelen) == len(RADENE)
    # Gruppens svar 12.12 kl. 12:45: ett hode, fordi tabellen er én. Var to.
    assert readme.count(HODET) == 1
    # Ankeret og linja står én gang, rett over tabellen.
    assert readme.count(f'<a name="demoen-og-den-ekte-versjonen"></a>\n\n{LINJA}\n\n{HODET}') == 1


# --- Mobil ---------------------------------------------------------------------


def test_mobil_staar_bare_i_linja_om_bildene_fra_smal_skjerm():
    """Ville feilet hvis setningen om mobil sto igjen i avsnittet «Første
    gang», eller linja om bildene fra smal skjerm mistet den."""
    readme = _readme()
    assert MOBIL not in readme
    # Gruppens svar 12.12 kl. 12:52 (rådet anbefalte det): linja har gruppens setning om
    # mobilen, ikke «mobil kanskje kommer senere», og begynner med smal skjerm.
    assert "mobil kanskje kommer senere" not in readme
    med_mobil = [linje for linje in readme.splitlines() if re.search(r"\bfra mobilen er videre arbeid\b", linje)]
    assert len(med_mobil) == 1 and med_mobil[0].startswith("Appen passer også på smal skjerm"), med_mobil
    foerste_gang = [linje for linje in readme.splitlines() if linje.startswith("**Første gang**")]
    assert len(foerste_gang) == 1
    # Resten av avsnittet står ordrett: det slutter med setningen før. Story
    # 8.37c: setningen om omvisningen er ny, og avtrykket er regnet på nytt.
    assert foerste_gang[0].endswith(
        "Første gang starter omvisningen av seg selv på oversikten, og «Omvisning» øverst starter den igjen."
    )
    assert _avtrykk(foerste_gang[0]) == "d99f480b42e9da48"


# --- «Med Docker» og «Designen» -----------------------------------------------


def test_med_docker_desktop_lenker_til_stegene_der_kommandoene_staar():
    """Story 9.34 (gruppens svar 09.12 kl. 20:50): «Med Docker Desktop» er ett
    avsnitt med lenken til steg 1–4. Kommandoene, adressen og hva «Serving on»
    betyr, som sto i underpunktet «Med Docker» fra 9.32, står i
    docs/installasjon.md. Ville feilet hvis avsnittet manglet, eller et av
    faktaene ikke sto noe sted."""
    avsnittet = [linje for linje in _til_faglaerer() if linje.startswith("**Med Docker Desktop:**")]
    # Gruppens svar 10.12 kl. 11:40 (spørsmål A): så demoen.
    assert avsnittet == [
        "**Med Docker Desktop:** [steg 1–4](docs/installasjon.md#med-docker-desktop), så [demoen](docs/installasjon.md#demoen)."
    ]
    installasjonen = (ROT / "docs" / "installasjon.md").read_text(encoding="utf-8")
    for del_ in (
        "docker compose up --build demo",
        "docker compose --profile demo down",
        "http://127.0.0.1:8000",
        "`Serving on http://0.0.0.0:8000`",
        "Den linja betyr bare at demoen kjører.",
    ):
        assert del_ in installasjonen, del_


def test_designen_sier_hvem_som_tegnet_og_hvem_som_valgte():
    """Ville feilet hvis underpunktet ikke sa at KI-assistenten tegnet
    forslaget og skissene, at gruppen valgte og endret, eller mistet lenken."""
    linjene = [linje for linje in _til_faglaerer() if linje.startswith("  - Designen: ")]
    assert len(linjene) == 1
    linja = linjene[0]
    for ordet in ("KI-assistenten", "forslaget", "skissene", "gruppen valgte", "endret"):
        assert ordet in linja, ordet
    assert linja.endswith("[historien om designen](docs/designen.md)")
    # Gruppens svar 04.12 kl. 21:58: leddet fra svaret 03.12 kl. 21:30 står.
    assert "tegnet designforslaget etter gruppens bestilling og skissene" in linja
    # Kortere enn før storyen (26 ord).
    assert len(linja.split()) < 26


# --- «Status» -------------------------------------------------------------------


def test_status_har_tre_knapper_med_de_samme_punktene():
    """Ville feilet hvis en knapp manglet, het noe annet, sto i en annen
    rekkefølge, eller et punkt var borte, nytt eller skrevet om."""
    knappene = _knappene(_status())
    assert [navn for navn, _ in knappene] == list(PUNKTENE)
    for navn, innhold in knappene:
        linjene = innhold.splitlines()
        assert all(linje.startswith("- ") for linje in linjene), (navn, linjene)
        assert tuple(_avtrykk(linje) for linje in linjene) == PUNKTENE[navn], navn
    # Ingen punkter står utenfor knappene.
    utenfor = re.sub(r"<details>.*?</details>", "", _status(), flags=re.S)
    assert not [linje for linje in utenfor.splitlines() if linje.startswith("- ")]


def test_linja_under_status_har_tallene_fra_listene():
    """Tallene regnes av listene bak knappene. Ville feilet hvis et punkt kom
    til eller falt ut uten at tallet i linja fulgte, eller linja ikke sto
    først under «Status»."""
    status = _status()
    lister = {navn: innhold.splitlines() for navn, innhold in _knappene(status)}
    ferdig, ekstra, neste = (len(lister[navn]) for navn in ("Ferdig", "Ekstra, ferdig", "Neste i v1"))
    assert neste == 1 and "README-en" in lister["Neste i v1"][0]
    # Gruppens svar 04.12 kl. 21:58: «punkter ferdig» og «ekstra ferdig», så linja sier hva tallene er.
    # Gruppens svar 12.12 kl. 12:40: «Versjon 1 leveres 15.12.2026», uten «og README-prøven
    # står igjen». Prøven står fortsatt bak knappen «Neste i v1».
    linja = f"Versjon 1 leveres 15.12.2026: {ferdig} punkter ferdig og {ekstra} ekstra ferdig."
    assert status.startswith(f"\n{linja}\n\n<details>\n<summary>Ferdig</summary>\n"), status[:200]


def test_avsnittene_under_knappene_staar_synlige_med_lenkene():
    """Ville feilet hvis avsnittene sto bak en knapp, mistet lenkene til
    sprintstatusen og planen, eller en setning som ikke står et annet sted i
    README-en. De to setningene som er tatt ut, står ikke lenger der."""
    etter = _status().rsplit("\n</details>\n", 1)[1].strip()
    assert "<details>" not in etter
    regelen, resten = etter.split("\n\n")
    assert regelen.startswith("Det som står under «Ekstra», er ikke lovet i briefen")
    # Gruppens svar 12.12 kl. 12:40: lenken til PRD-en, der §2 skiller det briefen lover,
    # fra det ekstra. Ville feilet hvis lenken manglet, eller PRD-en ikke lenger sa det.
    prd = "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md"
    assert f"[PRD-en]({prd}#kjerne-ekstra-og-senere)" in regelen
    prd_teksten = (ROT / prd).read_text(encoding="utf-8")
    assert "\n### Kjerne, ekstra og senere\n" in prd_teksten
    assert "**Kjerne** er det briefen v8 lover" in prd_teksten
    assert "**Ekstra** er det som er bygget utover briefen." in prd_teksten
    assert "senest én uke før innleveringen" not in regelen
    assert resten.startswith("«Ferdig» betyr flettet til main. Rundt appen er dette også ferdig: ")
    for del_ in (
        "Hentingen fyller hull i kursserien neste gang den henter.",
        # Gjennomgangen (GT3): hele setningen, med målingen etterpå.
        "Fra 29.10 går hentingen av seg selv hver kveld på en PC i gruppen, og etterpå måler den "
        "omsetningen for andre aksjer på Oslo Børs med kallene som er igjen av dagen.",
        "Det som bygges etter demoen, skal vises i begge versjonene.",
        # Gjennomgangen (AK1): raden i tabellen sier ikke at demoen selv sier det.
        "Demoen sier selv at en endring i lista ikke tas i bruk der.",
        "Børsmeldinger er ikke med i v1, fordi Euronext ikke ga tillatelse til automatisert henting (plan B).",
        "](_bmad-output/implementation-artifacts/sprint-status.yaml)",
        "](_bmad-output/planning-artifacts/epics.md)",
    ):
        assert del_ in resten, del_
    # Tatt ut, fordi de står et annet sted i README-en: «Vis meg rundt» og
    # kommandoen for dokumenttestene, og raden «Endringer i lista» i tabellen.
    assert "Hver side har «Vis meg rundt»" not in etter
    assert "Bare i den ekte versjonen tas endringer i lista i bruk" not in etter
    readme = _readme()
    # Story 8.37c: omvisningen står fortsatt et annet sted i README-en.
    # Story 9.34: nå i avsnittet «Demoen» under «Til faglærer».
    assert "du finner den igjen under «Omvisning» øverst" in readme
    assert "`uv run pytest --dokumentene`" in readme
    assert (
        "| Endringer i lista | Tas ikke i bruk, fordi demoen ikke henter | Venter på hentingen etter kl. 22 |" in readme
    )
