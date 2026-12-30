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

Story 9.35, etter gruppens tekst 14.12 kl. 14:05–15:10 (`bcc2f20f`) og svaret
kl. 18:35: tabellen heter «Forskjellen på den ekte versjonen og demoen», med
den ekte versjonen i første kolonne, og står etter «Installasjon av demoen,
uten nøkkel». 8.46, 8.47 og 8.48 er avgjort som flettet, og tiden er målt, så
hver rad og hvert punkt er låst ordrett. Bare 8.49 har to varianter.
"""

import hashlib
import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
# Story 9.35 (svarene 14.12 kl. 14:05–15:10, `bcc2f20f`): ny overskrift, og den
# ekte versjonen i første kolonne.
OVERSKRIFTEN = "### Forskjellen på den ekte versjonen og demoen"
HODET = "| | Den ekte versjonen | Demoen |\n|---|---|---|\n"
KNAPPEN = "Vis alle forskjellene"

# Første celle og hele raden, ordrett. Story 9.35 (svarene 14.12 kl. 14:05–15:10,
# `bcc2f20f`): kolonnene er byttet, så ingen rad er lik raden fra 16b5fb47 eller
# mockupen, og avtrykkene er erstattet av radene selv. «Trenger» har plassen fra
# 8.47 (`870b8036`), «Klar» tiden fra svaret kl. 18:35, og «Følg en aksje» 8.46.
RADENE = (
    (
        "Kurser",
        # Rettet 2026-12-23 (story 2.28, gruppens svar kl. 12:56): også før kl. 22 for forrige børsdag.
        "| Kurser | Ekte sluttkurser fra Oslo Børs, hentet fra EODHD når appen startes etter kl. 22 på en børsdag, og før kl. 22 "
        "for forrige børsdag hvis den mangler. Dagens vurdering lagres per aksje | Oppdiktede selskaper og kurser («Demoversjon») |",
    ),
    (
        "Trenger",
        "| Trenger | En gratis nøkkel fra EODHD, og 9,5 GB ledig, eller 15,3 GB hvis Ollama ikke er installert "
        "fra før, for KI-teksten på Windows | Ingen konto og ingen nøkkel |",
    ),
    (
        "Klar",
        "| Klar | Etter første henting, som skjer når appen startes første gang (ca. 8 minutter). Før kl. 22 "
        "på en børsdag hentes forrige børsdag. Børsdagene før får signalet regnet i ettertid, merket «i "
        "ettertid» og uten KI-tekst | Med en gang |",
    ),
    ("KI-tekst", None),
    # Rettet 2026-12-19 (story 2.29): lista hentes også på nytt én gang i uka.
    # Var «hentet ved første henting» og ikke mer.
    (
        "Følg en aksje",
        "| Følg en aksje | Lista over aksjene på Oslo Børs, hentet ved første henting, og på nytt én gang i uka "
        "når en henting kjører en dag børsen er stengt | De oppdiktede selskapene |",
    ),
    ("Dagen", "| Dagen | Den siste børsdagen som er hentet | Fast: fredag 09.10.2026 |"),
    (
        "Notatene",
        "| Notatene | Notatkort, ett per aksje, lagret i basen på maskinen | Notatkort, bare til demoen "
        "startes på nytt |",
    ),
    (
        "Endringer i lista",
        "| Endringer i lista | Venter på hentingen etter kl. 22 | Tas ikke i bruk, fordi demoen ikke henter |",
    ),
    (
        "Neste henting",
        "| Neste henting | Bak «Oppdatert» øverst står når nye kurser tidligst kan hentes | Står ikke |",
    ),
    (
        "Investorsiden",
        "| Investorsiden | Selskapets egen side, i en ny fane, når appen har adressen | En oppdiktet side i "
        "appen, i samme fane |",
    ),
    (
        "«Åpne eodhd.com»",
        "| «Åpne eodhd.com» | Registreringen hos EODHD, i en ny fane | En side i appen med en tegning laget av KI |",
    ),
)
# 8.49 er ikke avgjort: med 8.49 sier raden at siden sier hvorfor uten modell, ellers ingenting.
KI_TEKST = tuple(
    "| KI-tekst | Gemma på maskinen, installert automatisk første gang på Windows, eller en egen nøkkel til en "
    f"KI-tjeneste.{uten_modell} | Ferdige tekster for siste dag, også «Børsdagen kort fortalt», laget én gang "
    "med Gemma |"
    for uten_modell in (" Uten modell sier siden hvorfor", "")
)
# Story 9.35 (svarene 14.12 kl. 14:05–15:10, `bcc2f20f`): «**Første gang**» er tatt ut, og
# advarselen står i steg 3 for hver versjon, ordrett.
ADVARSLENE = (
    "Første gang kommer en sikkerhetsadvarsel. Windows: klikk «Mer informasjon» og så «Kjør likevel». "
    "Mac: høyreklikk fila og velg Åpne; fra macOS 15 klikker du «Åpne likevel» under Systeminnstillinger > "
    "Personvern og sikkerhet. Mer hjelp: [Windows](docs/hjelp.md#windows-advarer-mot-fila) og "
    "[Mac](docs/hjelp.md#mac-sier-at-fila-ikke-kan-åpnes).",
    "Første gang kommer den samme sikkerhetsadvarselen som for den ekte versjonen: Windows: klikk «Mer "
    "informasjon» og så «Kjør likevel». Mac: høyreklikk fila og velg Åpne; fra macOS 15 klikker du «Åpne "
    "likevel» under Systeminnstillinger > Personvern og sikkerhet.",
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
# «Ekstra, ferdig». Et sett var de to variantene: flettet først, så uten storyen,
# som er punktet fra 16b5fb47. Story 9.35: 8.46 og 8.48 er flettet, og 8.47 avgjort
# som flettet (svaret 14.12 kl. 18:35), så bare varianten for flettet står.
EKSTRA = (
    {"b29c779d729d2a3d"},
    {"f11eb1c5e02de87f"},
    # 8.47: installasjonen uten valg.
    {"baadaf4eb1cc943b"},
    # 8.46: hele lista fra Oslo Børs. Beskjeden 14.12 kl. 21:00: «Din egen liste» med
    # nøkkelstatusen og ferdige lister, ikke «kom i gang» i tre steg.
    {"0e8bc992f9503d76"},
    # 8.48: omvisningen i to deler.
    {"65039fde51080385"},
    # 8.41: tilbake-lenken.
    {"e9addc008640b25d"},
    # Rettet 2026-12-23 (story 2.28, gruppens svar kl. 12:56): «Hentingen», med «Bak «Oppdatert»» og
    # «Kurser om morgenen» slått sammen. Var 2d1cdeaf4ff58c38.
    {"881f8ad483ac44fd"},
    # Rettet 2026-12-21 (story 8.53, gruppens svar 20.12 kl. 21:20): punktet sier «De 18 mest omsatte».
    # Var bd4cc416254b86f2 med «De 15 mest omsatte».
    {"b1ab94745712ddd2"},
    # Rettet 2026-12-30 (story 8.55 og 8.58, gruppens svar kl. 20:00): nytt punkt om «Slett linja» med
    # «Angre» og «Legg til i lista», så lista har ni punkter.
    {"06c3eaef7ce2f618"},
)
# Story 9.35: Mac er «ikke prøvd på en ekte Mac» (svaret 14.12 kl. 15:20, `29675689`), var
# 49a5c6439f1f335f. «Funnene som ikke ble bygget» er tatt ut, fordi U140 er rettet i #224
# (svaret kl. 14:50, `f4bb8168`), så lista har fire punkter.
# Beskjeden 14.12 kl. 21:00: «På Mac skal appen virke», var e1c25559fbf31246.
# Gruppens svar 16.12 kl. 23:38: «Kurser om morgenen» og «Omsetningen i «Følg en aksje»»
# står sist, ordrett, så lista har seks punkter.
# Rettet 2026-12-23 (story 2.28, gruppens svar kl. 12:56): «Kurser om morgenen» er ferdig og står i
# «Hentingen» under «Ekstra, ferdig», så lista har fem punkter. Var også 336910ee318cc07c.
SENERE = (
    "d6162ee2547ddee1",
    "7bb5af94ba0d39d1",
    "c2be8911144654e5",
    "daf8d6fdba98ad60",
    "a16f4bdb069325aa",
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


def _raden_stemmer(navn: str, raden: str | None, linje: str) -> bool:
    if raden is not None:
        return linje == raden
    return {"KI-tekst": lambda: linje in KI_TEKST}[navn]()


# --- Tabellen ------------------------------------------------------------------


def test_tre_rader_staar_synlige_rett_under_linja():
    """Story 9.35 (00:15 og mockupen 02:00): hele tabellen står synlig under
    overskriften i «Kom i gang», uten knappen. Svarene 14.12 kl. 14:05–15:10
    (`bcc2f20f`): tabellen står rett etter «Installasjon av demoen, uten
    nøkkel» og før «KI-teksten», «API-nøkler» og linja til installasjonen.
    Ville feilet hvis en del av tabellen sto bak en knapp igjen, eller tabellen
    sto et annet sted."""
    readme = _readme()
    assert f"<summary>{KNAPPEN}</summary>" not in readme and "**Demoen og den ekte versjonen:**" not in readme
    kom_i_gang = readme.split("\n## Kom i gang: nedlasting og installasjon\n", 1)[1].split("\n## ", 1)[0]
    assert kom_i_gang.count(f"\n{OVERSKRIFTEN}\n\n{HODET}") == 1
    overskriftene = re.findall(r"^### (.+)$", kom_i_gang, re.M)
    assert overskriftene == [
        "Den ekte versjonen (anbefalt)",
        "Installasjon av demoen, uten nøkkel",
        OVERSKRIFTEN.removeprefix("### "),
        "KI-teksten",
        "API-nøkler",
    ], overskriftene
    assert kom_i_gang.index(f"\n{OVERSKRIFTEN}\n") < kom_i_gang.index(
        "**Docker, uv, Linux og hjelp når du står fast:**"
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
    """Alle 11 radene står én gang i README-en. Story 9.35 (svarene 14.12 kl.
    14:05–15:10, `bcc2f20f`): steg 6 har en egen tabell med snarveiene, så
    radene telles i tabellen, og hver rad står én gang i hele README-en."""
    readme = _readme()
    radene = _rader(_tabelldelen())
    assert len(radene) == len(set(radene)) == len(RADENE)
    linjene = readme.splitlines()
    for linje in radene:
        assert linjene.count(linje) == 1, linje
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
    # Gruppens svar 14.12 kl. 23:44: «Flere bilder» er byttet med «Bilder av appen», som sier
    # «også på smal skjerm» om demoen.
    flere = [linje for linje in readme.splitlines() if linje.startswith("**Bilder av appen:** ")]
    assert (
        len(flere) == 1
        and "[demoen](docs/appen/bilder.md), med oppdiktede selskaper og også på smal skjerm" in flere[0]
    ), flere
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
    # Story 9.35: setningene om snarveien og omvisningen står i stegene, så avsnittet
    # har bare advarselen og lenkene, som i mockupen. Svarene 14.12 kl. 14:05–15:10
    # (`bcc2f20f`): «**Første gang**» er tatt ut, og advarselen står i steg 3 for den
    # ekte versjonen og for demoen, ordrett. Var avtrykket 5df5e8539e810749.
    assert not [linje for linje in readme.splitlines() if linje.startswith("**Første gang**")]
    foerste_gang = [linje for linje in readme.splitlines() if linje.startswith("Første gang kommer ")]
    assert foerste_gang == list(ADVARSLENE), foerste_gang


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
    assert tuple(_avtrykk(linje) for linje in senere) == SENERE, senere
    assert senere[2] == f"- **Børsmeldinger:** {BOERSMELDINGER}", senere[2]
    # Ingen punkter står utenfor listene.
    alle = [linje for linje in status.splitlines() if linje.startswith("- ")]
    assert alle == ferdig + ekstra + senere


def test_linja_under_status_har_tallene_fra_listene():
    """Tallene regnes av listene. Ville feilet hvis et punkt kom til eller falt
    ut uten at tallet i linja fulgte, eller linja ikke sto først under «Status».
    Story 9.35 (00:24 og mockupen): uten «README-prøven står igjen», og med
    README-prøvene og brukertestene i samme avsnitt. Svaret 14.12 kl. 18:35:
    prøven 14.12 er tatt, med forbeholdet om kursene. Gruppens svar 15.12 kl.
    10:19: uten «Versjon 1 er ferdig»."""
    status = _status()
    ferdig, ekstra = (len(_lista(n)) for n in ("Ferdig", "Ekstra, ferdig"))
    linja = (
        f"{ferdig} punkter er ferdige, i tillegg til {ekstra} ekstra. README-prøvene ble tatt "
        "07.12, 13.12 og 14.12, den siste uten hentingen av kursene, og brukertestene står i "
        "[docs/brukertest.md](docs/brukertest.md)."
    )
    assert status.startswith(f"\n{linja}\n\n### Ferdig\n"), status[:300]
    assert "README-prøven står igjen" not in status and "Neste i v1" not in status


def test_avsnittene_under_knappene_staar_synlige_med_lenkene():
    """Ville feilet hvis avsnittet etter listene manglet, mistet lenkene til
    sprintstatusen og planen, eller en setning fra mockupen. Story 9.35 (00:24 og
    mockupen): setningen om «Ekstra» og «senest én uke før innleveringen» er tatt
    ut, og Børsmeldinger står under «Senere, ikke i v1»."""
    status = _status()
    # Story 9.35: teksten rett etter lista. Indeksen var 2, som gir «---»; testen var ikke kjørt i b5aeb6c0.
    etter = status.split("\n### Senere, ikke i v1\n", 1)[1].split("\n\n", 2)[1].strip()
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
    # Story 9.35 (`bcc2f20f`): den ekte versjonen i første kolonne.
    assert (
        "| Endringer i lista | Venter på hentingen etter kl. 22 | Tas ikke i bruk, fordi demoen ikke henter |" in readme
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
