"""Story 9.32: README-runden etter 9.31 (gruppens svar 04.12 kl. 18:42–18:48,
spesifikasjonen spec-9-32-readme-runden.md).

Testene leser bare README-en. Radene i tabellen og punktene under «Status»
er låst med avtrykk av linjene slik de sto på 16b5fb47, før storyen, så ingen
rad og ingen punkter kan skrives om uten at en test feiler.

Story 9.35 (gruppens mål for README-en i README-mockup.md, svaret 14.12 kl.
02:00, med tilleggene 00:15–02:07; spesifikasjonen
spec-9-35-readme-foer-innleveringen.md): tabellen er én tabell med 11 rader
under «### Demoen og den ekte versjonen» i «Kom i gang», «Til faglærer» og
linja om 390 px er tatt ut, og «Status» har «Ferdig», «Ekstra, ferdig» og
«Senere, ikke i v1» som overskrifter. Linjene som er uendret fra 16b5fb47, har
avtrykkene derfra. De andre er låst med avtrykket av den nye linja, eller, der
et tall skal måles eller en story avgjøres, med en regex eller to ferdige
varianter, så den eneste friheten er det målte tallet eller varianten.
Plassholderne med doble hakeparenteser passer ikke med noen av dem, så testene
feiler til de er fylt, med vilje.
"""

import hashlib
import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
OVERSKRIFTEN = "### Demoen og den ekte versjonen"
HODET = "| | Demoen | Den ekte versjonen |\n|---|---|---|\n"
KNAPPEN = "Vis alle forskjellene"

# Første celle og de 16 første tegnene av sha256 av hele raden. Avtrykkene
# fra 16b5fb47 står der raden er uendret; de andre er raden fra mockupen.
RADENE = (
    # Story 8.38 (AK16, spørsmål 15): «Demoversjon», ikke «Eksempeltall», som stripa.
    ("Kurser", "f8a5d7fe35b905e0"),
    ("Trenger", None),
    ("Klar", None),
    ("KI-tekst", None),
    ("Følg en aksje", None),
    ("Dagen", "5d1f3e721e655979"),
    # Story 9.35: notatkortene (8.37b), som i mockupen.
    ("Notatene", "a5e490e90b71d397"),
    # Story 8.38 (AK20): «Venter på hentingen etter kl. 22», som den gule boksen.
    ("Endringer i lista", "84d03bd426dd965f"),
    # Story 9.35: «Står ikke», som i mockupen.
    ("Neste henting", "35841ae3f8a4f512"),
    # Story 9.35: «når appen har adressen» står, fordi lenken bare vises da
    # (src/templates/_investorboble.html); mockupen har ikke leddet.
    ("Investorsiden", "80626ccb63ad7ded"),
    # Story 9.35: uten «fordi demoen ikke trenger nøkkel», som i mockupen.
    ("«Åpne eodhd.com»", "ea207c1dd854b422"),
)
# Radene med et tall som måles, eller en variant for 8.46 og 8.47. Tallet er den eneste friheten.
TRENGER = re.compile(
    r"\| Trenger \| Ingen konto og ingen nøkkel \| En gratis nøkkel fra EODHD, og "
    r"(?:ca\. )?\d+(?:,\d+)?[  ]GB ledig for KI-teksten på Windows \|"
)
KLAR = re.compile(
    r"\| Klar \| Med en gang \| Etter første henting, som skjer når appen startes første gang "
    r"\((?:ca\. )?\d+(?:–\d+)? minutter\)\. Før kl\. 22 på en børsdag hentes forrige børsdag\. "
    r"Børsdagene før får signalet regnet i ettertid, merket «i ettertid» og uten KI-tekst \|"
)
KI_TEKST = tuple(
    "| KI-tekst | Ferdige tekster for siste dag, også «Børsdagen kort fortalt», laget én gang med Gemma | "
    f"Gemma på maskinen, {hvordan}, eller en egen nøkkel til en KI-tjeneste. Uten modell sier siden hvorfor |"
    for hvordan in ("installert automatisk første gang på Windows", "som vinduet i Windows tilbyr å hente første gang")
)
FOLG_EN_AKSJE = tuple(
    f"| Følg en aksje | De oppdiktede selskapene | Lista over aksjene på Oslo Børs, {hvordan} |"
    for hvordan in ("hentet ved første henting", "når den er lest inn med `--les-boerslista`")
)

# Punktene under «Status», med teksten fra mockupen. Uendret fra 16b5fb47: 1, 2, 3 og 8.
FERDIG = (
    "324cb5a34a8485a3",
    "5449658bb38842da",
    "2b585c0bde13c85e",
    "408f5c665e2695b2",
    "35c8f565780e6eea",
    "cd5043b67219166e",
    "ff06fb4bfd7058ba",
    "c7357866a6057491",
)
# «Ekstra, ferdig». Et sett er de to variantene: flettet først, så uten storyen,
# som er punktet fra 16b5fb47.
EKSTRA = (
    {"b29c779d729d2a3d"},
    {"f11eb1c5e02de87f"},
    # 8.47: installasjonen uten valg.
    {"baadaf4eb1cc943b", "1bf2d13a3d5aa223"},
    # 8.46: hele lista fra Oslo Børs.
    {"283e28220dfc9fe2", "9969e08027064c1a"},
    # 8.48: omvisningen i to deler.
    {"65039fde51080385", "1c9dff523b3f0487"},
    # 8.41: tilbake-lenken.
    {"e9addc008640b25d"},
    {"2d1cdeaf4ff58c38"},
    {"bd4cc416254b86f2"},
)
SENERE = (
    "49a5c6439f1f335f",
    "7bb5af94ba0d39d1",
    "c2be8911144654e5",
    "daf8d6fdba98ad60",
)
FUNNENE = re.compile(
    r"- \*\*Funnene som ikke ble bygget:\*\* (?:U140|U137, U138 og U140) fra brukertest 2 "
    r"\(\[UX-loggen\]\(docs/ux-logg\.md\)\)\."
)
# Gruppens godkjente ordlyd i dagsfila 14.12, ordrett.
BOERSMELDINGER = "Euronext hadde ikke gitt tillatelse til automatisert henting innen fristen 28.09, så plan B gjelder."
MOBIL = "Mobil kommer kanskje senere"


def _readme() -> str:
    return (ROT / "README.md").read_text(encoding="utf-8")


def _avtrykk(linje: str) -> str:
    return hashlib.sha256(linje.encode("utf-8")).hexdigest()[:16]


def _rader(tabell: str) -> list[str]:
    """Radene i en tabell, uten hodet."""
    assert tabell.startswith(HODET), tabell[:80]
    linjene = tabell[len(HODET) :].splitlines()
    assert all(linje.startswith("| ") and linje.endswith(" |") for linje in linjene), linjene
    return linjene


def _tabelldelen() -> str:
    """Tabellen under «### Demoen og den ekte versjonen», til første tomme linje."""
    return _readme().split(f"\n{OVERSKRIFTEN}\n\n", 1)[1].split("\n\n", 1)[0] + "\n"


def _status() -> str:
    return _readme().split("\n## Status\n", 1)[1].split("\n## ", 1)[0]


def _lista(navn: str) -> list[str]:
    """Punktene under «### navn» i «Status»."""
    treff = re.search(r"\n### " + re.escape(navn) + r"\n\n(.*?)\n\n", _status(), re.S)
    assert treff, navn
    return treff.group(1).splitlines()


def _raden_stemmer(navn: str, avtrykk: str | None, linje: str) -> bool:
    if avtrykk is not None:
        return _avtrykk(linje) == avtrykk
    return {
        "Trenger": lambda: bool(TRENGER.fullmatch(linje)),
        "Klar": lambda: bool(KLAR.fullmatch(linje)),
        "KI-tekst": lambda: linje in KI_TEKST,
        "Følg en aksje": lambda: linje in FOLG_EN_AKSJE,
    }[navn]()


# --- Tabellen ------------------------------------------------------------------


def test_tre_rader_staar_synlige_rett_under_linja():
    """Story 9.35 (00:15 og mockupen 02:00): hele tabellen står synlig under
    overskriften «Demoen og den ekte versjonen» i «Kom i gang», etter «API-nøkler»
    og linja til installasjonen, uten knappen. Ville feilet hvis en del av
    tabellen sto bak en knapp igjen, eller tabellen sto et annet sted."""
    readme = _readme()
    assert f"<summary>{KNAPPEN}</summary>" not in readme and "**Demoen og den ekte versjonen:**" not in readme
    kom_i_gang = readme.split("\n## Kom i gang: nedlasting og installasjon\n", 1)[1].split("\n## ", 1)[0]
    assert kom_i_gang.count(f"\n{OVERSKRIFTEN}\n\n{HODET}") == 1
    assert kom_i_gang.index("\n### API-nøkler\n") < kom_i_gang.index(f"\n{OVERSKRIFTEN}\n")
    assert kom_i_gang.index("**Docker, uv, Linux og hjelp når du står fast:**") < kom_i_gang.index(
        f"\n{OVERSKRIFTEN}\n"
    )


def test_de_sju_andre_staar_bak_knappen_i_samme_rekkefoelge():
    """Story 9.35 (00:15): de 11 radene står i rekkefølgen fra instruksjonen.
    Ville feilet hvis en rad manglet, sto i en annen rekkefølge, var skrevet om
    utenom det mockupen sier, eller en plassholder sto igjen."""
    radene = _rader(_tabelldelen())
    assert [linje.split("|")[1].strip() for linje in radene] == [navn for navn, _ in RADENE]
    for (navn, avtrykk), linje in zip(RADENE, radene, strict=True):
        assert _raden_stemmer(navn, avtrykk, linje), (navn, linje)


def test_ingen_rad_staar_to_ganger_og_ingen_er_borte():
    """Alle 11 radene står én gang i README-en."""
    readme = _readme()
    radene = [linje for linje in readme.splitlines() if linje.startswith("| ") and not linje.startswith("| |")]
    assert len(radene) == len(set(radene)) == len(RADENE)
    assert readme.count(HODET) == 1


# --- Mobil ---------------------------------------------------------------------


def test_mobil_staar_bare_i_linja_om_bildene_fra_smal_skjerm():
    """Story 9.35 (gruppens svar 14.12 kl. 01:21 og mockupen): linja om bildene
    fra smal skjerm er tatt ut, bildene står i en egen del på bildesiden, mobil
    står under «Senere, ikke i v1», og «Flere bilder» sier «også på smal skjerm».
    Ville feilet hvis linja sto igjen, delen på bildesiden manglet et av de fem
    bildene, eller «Første gang» var skrevet om."""
    readme = _readme()
    assert MOBIL not in readme and "mobil kanskje kommer senere" not in readme
    assert not [linje for linje in readme.splitlines() if linje.startswith("Bildene fra smal skjerm")]
    flere = [linje for linje in readme.splitlines() if linje.startswith("**Flere bilder:** ")]
    assert len(flere) == 1 and "[bildene av appen](docs/appen/bilder.md), også på smal skjerm" in flere[0], flere
    bildesiden = (ROT / "docs" / "appen" / "bilder.md").read_text(encoding="utf-8")
    delen = bildesiden.split("\n## Smal skjerm, 390 px\n", 1)[1]
    for fil in (
        "oversikten-390-demo.png",
        "notatene-brfe-390-demo.png",
        "investorsiden-brfe-390-demo.png",
        "boersometeret-390-demo.png",
        "folg-en-aksje-390-demo.png",
    ):
        assert f"](mobil/{fil})" in delen, fil
    foerste_gang = [linje for linje in readme.splitlines() if linje.startswith("**Første gang**")]
    assert len(foerste_gang) == 1
    # Story 9.35: setningene om snarveien og omvisningen står i stegene, så avsnittet
    # har bare advarselen og lenkene, som i mockupen.
    assert _avtrykk(foerste_gang[0]) == "5df5e8539e810749", foerste_gang[0]


# --- «Med Docker» og «Designen» -----------------------------------------------


def test_med_docker_desktop_lenker_til_stegene_der_kommandoene_staar():
    """Story 9.34 (gruppens svar 09.12 kl. 20:50): «Med Docker Desktop» er ett
    avsnitt med lenken til steg 1–4. Story 9.35 (samlet1 kl. 01:23 og mockupen):
    «Til faglærer» er tatt ut, og linja til installasjonen står etter «API-nøkler».
    Kommandoene, adressen og hva «Serving on» betyr, står i docs/installasjon.md.
    Ville feilet hvis linja manglet, eller et av faktaene ikke sto noe sted."""
    readme = _readme()
    assert "Til faglærer:" not in readme
    linja = "**Docker, uv, Linux og hjelp når du står fast:** [Installasjonen](docs/installasjon.md)."
    assert readme.count(linja) == 1
    installasjonen = (ROT / "docs" / "installasjon.md").read_text(encoding="utf-8")
    for del_ in (
        '<a name="med-docker-desktop"></a>Med Docker Desktop',
        '<a name="demoen"></a>',
        "docker compose up --build demo",
        "docker compose --profile demo down",
        "http://127.0.0.1:8000",
        "`Serving on http://0.0.0.0:8000`",
        "Den linja betyr bare at demoen kjører.",
    ):
        assert del_ in installasjonen, del_


def test_designen_sier_hvem_som_tegnet_og_hvem_som_valgte():
    """Ville feilet hvis det ikke sto noe sted at KI-assistenten tegnet forslaget
    og skissene, og at gruppen valgte og endret, eller lenken manglet. Story 9.35
    (mockupen 02:00): «Dokumentene» har bare lenken «historien om designen», og
    setningen står i docs/designen.md."""
    readme = _readme()
    dokumentene = readme.split("\n## Dokumentene\n", 1)[1].split("\n## ", 1)[0]
    assert dokumentene.count("[historien om designen](docs/designen.md)") == 1
    designen = " ".join((ROT / "docs" / "designen.md").read_text(encoding="utf-8").split())
    for ordet in ("KI-assistenten", "designforslaget", "skissene"):
        assert ordet in designen, ordet


# --- «Status» -------------------------------------------------------------------


def test_status_har_tre_knapper_med_de_samme_punktene():
    """Ville feilet hvis en liste manglet, het noe annet, sto i en annen
    rekkefølge, eller et punkt var borte, nytt eller skrevet om. Story 9.35
    (00:24 og mockupen): «Neste i v1» er borte, listene står under overskrifter,
    ikke bak knapper, og «Senere, ikke i v1» står sist."""
    status = _status()
    assert "<details>" not in status
    assert re.findall(r"^### (.+)$", status, re.M) == ["Ferdig", "Ekstra, ferdig", "Senere, ikke i v1"]
    ferdig, ekstra, senere = (_lista(n) for n in ("Ferdig", "Ekstra, ferdig", "Senere, ikke i v1"))
    for linjene in (ferdig, ekstra, senere):
        assert all(linje.startswith("- ") for linje in linjene), linjene
    assert tuple(_avtrykk(linje) for linje in ferdig) == FERDIG
    assert len(ekstra) == len(EKSTRA)
    for linje, lovlige in zip(ekstra, EKSTRA, strict=True):
        assert _avtrykk(linje) in lovlige, linje
    assert tuple(_avtrykk(linje) for linje in senere[:-1]) == SENERE, senere
    assert FUNNENE.fullmatch(senere[-1]), senere[-1]
    assert senere[2] == f"- **Børsmeldinger:** {BOERSMELDINGER}", senere[2]
    # Ingen punkter står utenfor listene.
    alle = [linje for linje in status.splitlines() if linje.startswith("- ")]
    assert alle == ferdig + ekstra + senere


def test_linja_under_status_har_tallene_fra_listene():
    """Tallene regnes av listene. Ville feilet hvis et punkt kom til eller falt
    ut uten at tallet i linja fulgte, eller linja ikke sto først under «Status».
    Story 9.35 (00:24 og mockupen): uten «README-prøven står igjen», og med
    README-prøvene og brukertestene i samme avsnitt."""
    status = _status()
    ferdig, ekstra = (len(_lista(n)) for n in ("Ferdig", "Ekstra, ferdig"))
    linja = (
        f"Versjon 1 er ferdig: {ferdig} punkter ferdig og {ekstra} ekstra ferdig. README-prøvene ble tatt "
        "07.12, 13.12 og 14.12, og brukertestene står i [docs/brukertest.md](docs/brukertest.md)."
    )
    assert status.startswith(f"\n{linja}\n\n### Ferdig\n"), status[:300]
    assert "README-prøven står igjen" not in status and "Neste i v1" not in status


def test_avsnittene_under_knappene_staar_synlige_med_lenkene():
    """Ville feilet hvis avsnittet etter listene manglet, mistet lenkene til
    sprintstatusen og planen, eller en setning fra mockupen. Story 9.35 (00:24 og
    mockupen): setningen om «Ekstra» og «senest én uke før innleveringen» er tatt
    ut, og Børsmeldinger står under «Senere, ikke i v1»."""
    status = _status()
    etter = status.split("\n### Senere, ikke i v1\n", 1)[1].split("\n\n", 2)[2].strip()
    assert etter.startswith("«Ferdig» betyr flettet til main. Rundt appen er dette også ferdig: "), etter[:200]
    for del_ in (
        "brukertestene og README-prøvene, README-en med installasjonen samlet, ruff i CI og i testene, "
        "den oppdaterte kvalitetssikringen og et ryddigere repo.",
        "Fra 29.10 går hentingen av seg selv hver kveld på en PC i gruppen.",
        "Detaljene står i [sprintstatusen](_bmad-output/implementation-artifacts/sprint-status.yaml) "
        "og i [planen](_bmad-output/planning-artifacts/epics.md).",
    ):
        assert del_ in etter, del_
    readme = _readme()
    assert "Det som står under «Ekstra», er ikke lovet i briefen" not in readme
    assert "brukertesten med én person" not in readme
    assert "Hver side har «Vis meg rundt»" not in readme
    # Story 9.35: at «Omvisning» øverst starter omvisningen igjen, står i hjelpen, og
    # kommandoen for dokumenttestene i kvalitetssikringen.
    assert "### Hva er «Omvisning»?" in (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
    kvalitetssikringen = (ROT / "docs" / "kvalitetssikring.md").read_text(encoding="utf-8")
    assert "`uv run pytest --dokumentene`" in kvalitetssikringen
    assert (
        "| Endringer i lista | Tas ikke i bruk, fordi demoen ikke henter | Venter på hentingen etter kl. 22 |" in readme
    )


# --- «Innhold» ------------------------------------------------------------------


def test_hver_lenke_i_innhold_finner_sitt_anker():
    """Story 9.35 (gruppens svar 14.12 kl. 01:53): lenkene i «Innhold» peker på
    ankrene slik overskriftene er etter storyen, og «Kom i gang» på ankeret til
    «Kom i gang: nedlasting og installasjon». Ville feilet hvis en lenke pekte
    på et anker som ikke finnes, eller ikke på overskriften. Bildet med de tre
    sjekkene står rett før «Innhold» (01:53 og mockupen)."""
    from test_docker import _ankrene

    readme = _readme()
    innhold = [linje for linje in readme.splitlines() if linje.startswith("**Innhold:** ")]
    assert len(innhold) == 1, innhold
    lenkene = re.findall(r"\[([^\]]+)\]\(#([^)]+)\)", innhold[0])
    assert [tekst for tekst, _ in lenkene] == [
        "Kom i gang",
        "Status",
        "Tester",
        "Dokumentene",
        "Mappestruktur",
        "Medlemmer",
    ], lenkene
    overskriftene = {
        re.sub(r"[^\w\- ]", "", o.lower()).replace(" ", "-") for o in re.findall(r"^## (.+)$", readme, re.MULTILINE)
    }
    ankrene = _ankrene(readme)
    for tekst, anker in lenkene:
        assert anker in ankrene, (tekst, anker)
        assert anker in overskriftene, (tekst, anker)
    assert ("Kom i gang", "kom-i-gang-nedlasting-og-installasjon") in lenkene
    foer = readme.split("\n\n" + innhold[0], 1)[0].rstrip("\n").split("\n\n")[-1]
    assert foer.startswith("![Toppen av aksjesiden i demoen") and foer.endswith(
        "\n*Hva signalet sier: Brattfjell Energi (oppdiktet) fikk 3 av 3 fredag. De tre sjekkene viser hvorfor.*"
    ), foer
