"""Story 3.1: Dockerfile, .dockerignore og compose.yaml.

Testene leser de tre filene som tekst og trenger verken Docker eller nett.
Selve imaget proeves i jobben docker i .github/workflows/tester.yml: ingen
data i imaget, Python 3.13, Oslo-tid, webserveren uten nett og hentingen uten
noekkel. Hvert kontrollpunkt er proevd med en mutant (spesifikasjonen,
Verification).

compose.yaml leses med en liten parser for akkurat denne fila, saa testene
ikke trenger en YAML-pakke. Den kjenner bare innrykk paa to og fire mellomrom
og lister med "- ".
"""

import re
import tomllib
from pathlib import Path

from dokumentene import INSTALLASJONEN, installasjonen, readme_og_installasjonen

ROT = Path(__file__).resolve().parent.parent
DOCKERFILE = ROT / "Dockerfile"
DOCKERIGNORE = ROT / ".dockerignore"
COMPOSE = ROT / "compose.yaml"
CI = ROT / ".github" / "workflows" / "tester.yml"


def _linjer(sti: Path) -> list[str]:
    """Linjene uten kommentarer og tomme linjer, med innrykket."""
    ut = []
    for linje in sti.read_text(encoding="utf-8").splitlines():
        uten = linje.split(" #")[0].rstrip() if not linje.lstrip().startswith("#") else ""
        if uten.strip():
            ut.append(uten)
    return ut


def _instruksjoner() -> list[tuple[str, str]]:
    """Dockerfile som (INSTRUKSJON, resten), med linjer som fortsetter slaatt sammen."""
    samlet, ut = "", []
    for linje in _linjer(DOCKERFILE):
        samlet += linje.strip()
        if samlet.endswith("\\"):
            samlet = samlet[:-1] + " "
            continue
        navn, _, resten = samlet.partition(" ")
        ut.append((navn.upper(), resten.strip()))
        samlet = ""
    # En siste linje som slutter med \ ville ellers forsvunnet uten at noen
    # test saa den (ECH10).
    assert not samlet, f"Dockerfile slutter midt i en instruksjon: {samlet!r}"
    return ut


def _blokk(linjer: list[str], innrykk: int) -> dict[str, list[str]]:
    """Deler linjene i blokker etter noekler med akkurat dette innrykket."""
    blokker: dict[str, list[str]] = {}
    navn = None
    for linje in linjer:
        rom = len(linje) - len(linje.lstrip())
        if rom == innrykk:
            navn = linje.strip().split(":")[0]
            blokker[navn] = [linje]
        elif rom > innrykk and navn is not None:
            blokker[navn].append(linje)
        elif rom < innrykk:
            navn = None
    return blokker


def _toppnivaa() -> dict[str, list[str]]:
    return _blokk(_linjer(COMPOSE), 0)


def _tjenester() -> dict[str, dict[str, list[str]]]:
    tjenester = _blokk(_toppnivaa()["services"][1:], 2)
    return {navn: _blokk(linjer[1:], 4) for navn, linjer in tjenester.items()}


def _apptjenester() -> dict[str, dict[str, list[str]]]:
    """Tjenestene som kjoerer appen fra imaget ose-signal. Story 10.2 la til
    ollama, et ferdig image med sine egne regler (TestOllama)."""
    return {navn: felt for navn, felt in _tjenester().items() if navn != "ollama"}


def _verdier(felt: list[str]) -> list[str]:
    """Verdien til et felt: listepunktene under det, eller verdien paa samme linje."""
    hode = felt[0].split(":", 1)[1].strip()
    punkter = [l.strip()[2:].strip().strip('"') for l in felt[1:] if l.strip().startswith("- ")]
    return punkter or ([hode] if hode else [])


class TestImaget:
    def test_python_er_313_som_ci(self):
        """Ville feilet hvis imaget brukte en annen Python enn CI."""
        fra = [r for i, r in _instruksjoner() if i == "FROM"]
        assert len(fra) == 1
        assert re.fullmatch(r"python:3\.13\.\d+-slim", fra[0]), fra
        assert re.search(r'python-version:\s*"3\.13"', CI.read_text(encoding="utf-8"))

    def test_avhengighetene_kommer_fra_uv_lock_uten_dev(self):
        """Ville feilet hvis imaget installerte pytest, eller ikke krevde at
        uv.lock stemmer."""
        kjoer = " ".join(r for i, r in _instruksjoner() if i == "RUN")
        assert "uv sync --locked --no-dev" in kjoer

    def test_uv_laster_aldri_ned_en_egen_python(self):
        """Ville feilet hvis uv kunne hente en annen Python under byggingen.
        Med python:3.12-slim lastet uv ned 3.13, og imaget kjoerte en Python
        Dockerfile ikke styrer (mutanten I5)."""
        miljoe = " ".join(r for i, r in _instruksjoner() if i == "ENV")
        assert "UV_PYTHON_DOWNLOADS=never" in miljoe

    def test_bare_koden_kopieres(self):
        """Ville feilet hvis hele mappa ble kopiert. Da er .dockerignore eneste
        vakt mot data/ og .env i imaget."""
        kopier = [r for i, r in _instruksjoner() if i == "COPY" and not r.startswith("--from")]
        assert kopier == ["pyproject.toml uv.lock ./", "src/ src/"]

    def test_ingen_noekkel_i_imaget(self):
        """AD-12: noekkelen kommer bare fra miljoeet naar hent kjoeres."""
        for instruksjon, resten in _instruksjoner():
            if instruksjon in ("ENV", "ARG", "LABEL"):
                assert "EODHD" not in resten.upper() and "KEY" not in resten.upper(), resten
        assert ".env" not in " ".join(r for i, r in _instruksjoner() if i in ("COPY", "ADD"))

    def test_ikke_root(self):
        """Ville feilet med USER root, USER 0 eller USER root:root (ECH9)."""
        bruker = [r for i, r in _instruksjoner() if i == "USER"]
        assert bruker and bruker[-1].split(":")[0] not in ("root", "0")

    def test_mappene_til_volumene_eies_av_brukeren(self):
        """Et nytt navngitt volum faar eieren fra mappa i imaget. Ville feilet
        hvis data/raa manglet eller ikke ble eid av ose. Da kunne hent bruke
        dagens kall og saa feile naar oeyeblikksbildet skrives (VG2)."""
        kjoer = " ".join(r for i, r in _instruksjoner() if i == "RUN")
        assert "mkdir -p data/db data/raa" in kjoer
        assert re.search(r"chown -R ose:ose data(\s|$)", kjoer), kjoer
        assert [r for i, r in _instruksjoner() if i == "USER"][-1] == "ose"

    def test_webserveren_er_waitress_uten_debug(self):
        """Svar 1 fra gruppen 08.10: waitress, aldri Flasks egen server og
        aldri debug. Ville feilet med flask run eller app.run."""
        cmd = [r for i, r in _instruksjoner() if i == "CMD"]
        assert len(cmd) == 1
        assert cmd[0] == '["waitress-serve", "--listen=0.0.0.0:8000", "--threads=8", "app:app"]'
        hele = "\n".join(_linjer(DOCKERFILE)).lower()
        assert "flask run" not in hele and "debug" not in hele

    def test_waitress_er_en_avhengighet_ikke_dev(self):
        prosjekt = tomllib.loads((ROT / "pyproject.toml").read_text(encoding="utf-8"))
        assert any(a.startswith("waitress") for a in prosjekt["project"]["dependencies"])

    def test_ingen_migrering_i_eget_steg(self):
        """Ville feilet hvis migrasjonene ble lagt i en egen kommando. Det ville
        sett ut som ryddig ansvarsdeling og brutt suksessmaalet «Drift»
        (story 3.1, 2.1b): begge inngangene migrerer gjennom aapne_base."""
        for instruksjon, resten in _instruksjoner():
            if instruksjon in ("RUN", "CMD", "ENTRYPOINT"):
                assert not re.search(r"migr|aapne_base", resten, re.I), resten
        assert "ENTRYPOINT" not in [i for i, _ in _instruksjoner()]
        # Story 3.3, svar 2: hent har entrypoint. Ingen entrypoint eller
        # command i compose-fila migrerer.
        for navn, felt in _tjenester().items():
            for noekkel in ("entrypoint", "command"):
                linjer = felt.get(noekkel, [f"{noekkel}:"])
                verdi = " ".join([linjer[0].split(":", 1)[1], *linjer[1:]])
                assert not re.search(r"migr|aapne_base", verdi, re.I), (navn, noekkel, verdi)


class TestDockerignore:
    def test_data_noekler_og_lokale_baser_holdes_ute(self):
        """AD-9: ville feilet hvis data/ eller en base kunne komme med."""
        moenstre = set(_linjer(DOCKERIGNORE))
        for krav in ("data/", ".env", ".env.*", "_privat/", ".git", "*.db", "*-raa-*.json"):
            assert krav in moenstre, krav

    def test_filmoenstrene_gjelder_ogsaa_under_src(self):
        """Et moenster uten **/ gjelder bare roten av konteksten, og
        COPY src/ src/ tar med alt under src/. Ville feilet hvis en base,
        en raadatafil eller __pycache__ under src/ kunne komme med (ECH1)."""
        moenstre = set(_linjer(DOCKERIGNORE))
        for krav in (
            "**/.env",
            "**/*.db",
            "**/*-raa-*.json",
            "**/*-raw-*.json",
            "**/raadata-*.json",
            "**/newsweb-*.json",
            "**/__pycache__/",
        ):
            assert krav in moenstre, krav

    def test_env_example_er_unntaket(self):
        moenstre = _linjer(DOCKERIGNORE)
        assert "!.env.example" in moenstre
        assert moenstre.index("!.env.example") > moenstre.index(".env.*")


class TestCompose:
    def test_alle_tjenestene_fra_samme_image(self):
        """Story 3.4 la til demo-lag og demo, fra samme image. Story 10.2 la
        til ollama, fra sitt eget image (TestOllama)."""
        assert set(_tjenester()) == {"app", "hent", "demo-lag", "demo", "ollama"}
        for navn, felt in _apptjenester().items():
            assert _verdier(felt["image"]) == ["ose-signal"], navn

    def test_begge_bygger_fra_repoet_og_henter_aldri_imaget(self):
        """Ville feilet hvis hent manglet build. Da ville docker compose run
        --rm hent paa en ny maskin hentet et image som heter ose-signal fra et
        register, og gitt det .env med noekkelen (BH2, ECH6)."""
        for navn, felt in _apptjenester().items():
            assert _verdier(felt["build"]) == ["."], navn
            assert _verdier(felt["pull_policy"]) == ["build"], navn

    def test_init_som_pid_1(self):
        """Ville feilet uten init. Da venter docker compose stop i 10 sekunder
        og dreper waitress midt i en forespoersel (ECH8)."""
        for navn, felt in _tjenester().items():
            assert _verdier(felt["init"]) == ["true"], navn

    def test_app_er_standard_og_hent_ligger_i_profilen(self):
        """Svar 2 og 3 fra gruppen 08.10: docker compose up starter bare
        webserveren. Ville feilet hvis hent startet med up og brukte kall."""
        tjenester = _tjenester()
        assert "profiles" not in tjenester["app"]
        assert "command" not in tjenester["app"]
        assert tjenester["hent"]["profiles"][0].split(":", 1)[1].strip() == '["hent"]'

    def test_hent_kjoerer_hentekommandoen(self):
        """Hentekommandoen kjoerer hentingen, uten ny kode (svar 2 og 3 i 3.1).
        Story 3.3, svar 2: som entrypoint og uten command, saa flagg legges
        til. Ville feilet med command, der flagget erstatter kommandoen (ECH7)."""
        hent = _tjenester()["hent"]
        assert hent["entrypoint"][0].split(":", 1)[1].strip() == '["python", "src/fetch_prices.py"]'
        assert "command" not in hent

    def test_bare_hent_har_noekkelen(self):
        """Svar 2 og 3: app har ingen noekkel og ingen env_file. hent har .env.
        Ville feilet hvis webserveren fikk noekkelen."""
        tjenester = _tjenester()
        assert "env_file" not in tjenester["app"] and "environment" not in tjenester["app"]
        for navn in ("demo-lag", "demo"):
            assert "env_file" not in tjenester[navn], navn
        assert _verdier(tjenester["hent"]["env_file"]) == [".env"]
        # Story 10.2 (svar 8): bare adressen til Ollama, ingen noekkel.
        assert [l.strip() for l in tjenester["hent"]["environment"][1:]] == ["OSE_KI_OLLAMA_URL: http://ollama:11434"]
        assert "env_file" not in tjenester["ollama"] and "environment" not in tjenester["ollama"]
        assert "EODHD" not in "\n".join(_linjer(COMPOSE)).upper()

    def test_porten_er_den_samme_overalt_og_ikke_5000(self):
        """Story 3.2b (gruppens svar 18.10 kl. 17:40): AirPlay-mottakeren på
        Mac bruker port 5000, så appen bruker 8000. Porten er den samme i
        Dockerfile, compose.yaml (begge tjenestene, inne og ute), app.run i
        src/app.py, CI og README-en. Ville feilet hvis 5000 sto igjen i en av
        dem, eller to av dem sa forskjellige porter.

        Gjennomgangen (BH3, ECH2): ogsaa docs/hjelp.md (svaret 18.10 kl.
        18:58 tok ut setningen om AirPlay). Fra 3.3h har hjelpen ingen
        Rettet-linjer, saa 5000 staar ingen steder i den. Alle port-linjene i
        compose telles (BH5), og adresser med localhost leses ogsaa (BH7)."""
        from urllib.parse import urlsplit

        from ki_lokal import STANDARD_URL

        dockerfile = (ROT / "Dockerfile").read_text(encoding="utf-8")
        compose = COMPOSE.read_text(encoding="utf-8")
        app_py = (ROT / "src" / "app.py").read_text(encoding="utf-8")
        ci = CI.read_text(encoding="utf-8")
        # Story 3.5i: adressene og «Serving on» staar i docs/installasjon.md.
        readme = readme_og_installasjonen()
        hjelp = _hjelp()
        # Adressen til Ollama (STANDARD_URL i ki_lokal.py) er en annen tjeneste (BH6).
        # Story 8.47, T1 (gruppens svar 14.12): Ollama fra vinduet på Windows
        # har sin egen port, 11435, og installasjonen sier den.
        ollama = {str(urlsplit(STANDARD_URL).port), "11435"}
        assert "8000" not in ollama

        def adressene(tekst: str) -> list[str]:
            return [p for p in re.findall(r"http://(?:127\.0\.0\.1|localhost):(\d+)", tekst) if p not in ollama]

        porter = {
            "EXPOSE": re.findall(r"^EXPOSE (\d+)$", dockerfile, re.MULTILINE),
            "waitress": re.findall(r"--listen=0\.0\.0\.0:(\d+)", dockerfile),
            "app.run": re.findall(r"app\.run\([^)]*port=(\d+)", app_py),
        }
        for tjeneste in ("app", "demo"):
            porter[f"compose {tjeneste}"] = []
            for verdi in _verdier(_tjenester()[tjeneste]["ports"]):
                treff = re.fullmatch(r"127\.0\.0\.1:(\d+):(\d+)", verdi)
                assert treff, (tjeneste, verdi)
                porter[f"compose {tjeneste}"] += list(treff.groups())
        porter["CI"] = adressene(ci)
        porter["README, adressene"] = adressene(readme)
        porter["README, Serving on"] = re.findall(r"Serving on http://0\.0\.0\.0:(\d+)", readme)
        porter["compose, kommentarene"] = adressene(compose)
        porter["hjelp, adressene"] = adressene(hjelp)
        porter["hjelp, Serving on"] = re.findall(r"Serving on http://0\.0\.0\.0:(\d+)", hjelp)
        for sted, funnet in porter.items():
            assert funnet, sted
        alle = {p for funnet in porter.values() for p in funnet}
        assert alle == {"8000"}, porter
        for navn, tekst in (
            ("Dockerfile", dockerfile),
            ("compose.yaml", compose),
            ("src/app.py", app_py),
            ("CI", ci),
            ("README.md og docs/installasjon.md", readme),
            ("docs/hjelp.md", hjelp),
        ):
            assert "5000" not in tekst, navn

    def test_porten_er_bare_paa_maskinen(self):
        """Betingelsen fra EODHD 21.09: lokalt, ikke publisert. Ville feilet
        med "8000:8000", som binder til alle adresser."""
        tjenester = _tjenester()
        porter = _verdier(tjenester["app"]["ports"])
        assert porter == ["127.0.0.1:8000:8000"]
        assert "ports" not in tjenester["hent"]
        # Story 3.4: demoen har samme port, saa app og demo kan ikke kjoere samtidig.
        assert _verdier(tjenester["demo"]["ports"]) == porter
        assert "ports" not in tjenester["demo-lag"]

    def test_navngitte_volumer_aldri_data_paa_maskinen(self):
        """Regel 22 og AD-11: ose-db og ose-raa er navngitte og atskilte. Ville
        feilet med ./data:/app/data, som rorer data/db/ose.db."""
        tjenester = _tjenester()
        assert _verdier(tjenester["hent"]["volumes"]) == ["ose-db:/app/data/db", "ose-raa:/app/data/raa"]
        assert _verdier(tjenester["app"]["volumes"]) == ["ose-db:/app/data/db"]
        toppvolumer = _blokk(_toppnivaa()["volumes"][1:], 2)
        assert set(toppvolumer) == {"ose-db", "ose-raa", "ose-demo", "ose-ki-ollama"}
        assert all(len(linjer) == 1 for linjer in toppvolumer.values()), "volumene skal ikke ha name:"

    def test_webserveren_har_ikke_oeyeblikksbildene(self):
        """Svar 1 i 3.2: app leser ikke ose-raa, saa den skal heller ikke kunne
        skrive der. Ville feilet hvis app fikk ose-raa tilbake."""
        assert not any("ose-raa" in v for v in _verdier(_tjenester()["app"]["volumes"]))

    def test_volumene_overlapper_ikke(self):
        """Story 3.2 og AD-11: ett volum over hele data/ tar med seg baade det
        som kan bygges opp igjen og det uerstattelige. Ville feilet med
        ose-data:/app/data, eller med to volumer paa samme mappe."""
        for navn, felt in _apptjenester().items():
            maal = [v.split(":")[1] for v in _verdier(felt["volumes"])]
            assert len(set(maal)) == len(maal), (navn, maal)
            for m in maal:
                assert m.rstrip("/") not in ("/app", "/app/data"), (navn, m)
                assert m.startswith("/app/data/"), (navn, m)
                andre = [a for a in maal if a != m]
                assert not any(a.startswith(m.rstrip("/") + "/") for a in andre), (navn, maal)

    def test_skrivebeskyttet_rot_med_tmp_som_tmpfs(self):
        """Svar 2 i 3.2: bare volumene og /tmp kan skrives. Ville feilet uten
        read_only, eller uten /tmp, som waitress trenger for svar over
        outbuf_overflow."""
        for navn, felt in _apptjenester().items():
            assert _verdier(felt["read_only"]) == ["true"], navn
            assert _verdier(felt["tmpfs"]) == ["/tmp"], navn

    def test_ci_proever_hent_med_de_samme_innstillingene(self):
        """Svar 2 i 3.2: prøven med skrivebeskyttet rot i CI bruker det
        compose.yaml gir hent. Ville feilet hvis compose-fila fikk en annen
        tmpfs, eller CI-steget mistet --read-only eller --tmpfs /tmp."""
        hent = _tjenester()["hent"]
        ci = CI.read_text(encoding="utf-8")
        steg = ci.split("- name: Hentingen med skrivebeskyttet rot", 1)[1].split("- name:", 1)[0]
        kjoeringer = [k for k in steg.split("docker run ")[1:] if "ose-signal:ci" in k]
        assert len(kjoeringer) == 2, len(kjoeringer)
        assert _verdier(hent["read_only"]) == ["true"]
        for kjoering in kjoeringer:
            flagg = kjoering.split("ose-signal:ci", 1)[0]
            assert "--read-only" in flagg
            for monteringspunkt in _verdier(hent["tmpfs"]):
                assert re.search(rf"--tmpfs {re.escape(monteringspunkt)}(\s|$)", flagg), monteringspunkt
            # Hvert volum i compose paa sin egen mappe, med samme navn bak ose-ci-ro-.
            for volum in _verdier(hent["volumes"]):
                navn, maal = volum.split(":")
                del_ = navn.removeprefix("ose-")
                assert re.search(rf"-v ose-ci-ro-{re.escape(del_)}:{re.escape(maal)}(\s|$)", flagg), volum

    def test_advarslene_om_basen_og_down_v(self):
        """Svar 3 i 3.2 og AD-7: «du kan slette basen» er feil raad. Ville
        feilet hvis kommentaren ved ose-db eller advarselen om down -v ble
        fjernet."""
        tekst = COMPOSE.read_text(encoding="utf-8")
        foer_db = tekst.split("\nvolumes:\n", 1)[1].split("\n  ose-db:", 1)[0]
        assert "vurdering" in foer_db and "AD-7" in foer_db
        assert "docker compose down -v" in tekst and "aldri -v" in tekst

    def test_demoen_har_bare_sitt_eget_volum(self):
        """Story 3.4: demoen roerer aldri den ekte basen eller oeyeblikksbildene.
        Ville feilet hvis demo eller demo-lag fikk ose-db eller ose-raa, eller
        ose-demo laa paa en annen mappe enn basen, der demo_sti() peker."""
        import lagring_sqlite

        assert lagring_sqlite.demo_sti().parent == Path(lagring_sqlite.BASE_STI).parent
        tjenester = _tjenester()
        mappe = _verdier(tjenester["app"]["volumes"])[0].split(":")[1]
        assert mappe == "/app/data/db"
        for navn in ("demo-lag", "demo"):
            assert _verdier(tjenester[navn]["volumes"]) == [f"ose-demo:{mappe}"], navn
        for navn in ("app", "hent"):
            assert not any("ose-demo" in v for v in _verdier(tjenester[navn]["volumes"])), navn

    def test_demoen_ligger_i_profilen_og_lager_basen_foerst(self):
        """Story 3.4: docker compose up starter ikke demoen, og demo venter til
        demo-lag har laget demobasen. Ville feilet uten profilen, eller med
        depends_on uten betingelsen, som starter demo foer basen finnes."""
        tjenester = _tjenester()
        for navn in ("demo-lag", "demo"):
            assert tjenester[navn]["profiles"][0].split(":", 1)[1].strip() == '["demo"]', navn
        avhengig = [l.strip() for l in tjenester["demo"]["depends_on"][1:]]
        assert avhengig == ["demo-lag:", "condition: service_completed_successfully"]
        assert "depends_on" not in tjenester["demo-lag"]

    def test_demo_lag_kjoerer_demokommandoen_og_demo_har_bryteren(self):
        """demo-lag kjoerer src/demo.py, og demo er webserveren med OSE_DEMO=1.
        Ville feilet hvis demo ikke hadde bryteren, og viste den ekte basen."""
        import app

        tjenester = _tjenester()
        assert tjenester["demo-lag"]["entrypoint"][0].split(":", 1)[1].strip() == '["python", "src/demo.py"]'
        assert "command" not in tjenester["demo-lag"]
        miljoe = [l.strip() for l in tjenester["demo"]["environment"][1:]]
        assert miljoe == [f'{app.I_DEMO}: "1"']
        assert "entrypoint" not in tjenester["demo"] and "command" not in tjenester["demo"]


class TestOllama:
    """Story 10.2, PR F: Ollama i compose som et eget valg (beslutningen
    05.10 kl. 16:53, svar 1 og 8 kl. 15:53). Erstatter testen fra 3.1 om at
    Ollama ikke var med ennaa."""

    def test_eget_valg_i_profilen_ki(self):
        """Ville feilet hvis docker compose up startet modellen."""
        ollama = _tjenester()["ollama"]
        assert ollama["profiles"][0].split(":", 1)[1].strip() == '["ki"]'

    def test_porten_bare_paa_maskinen(self):
        """Svar 8: porten publiseres bare paa 127.0.0.1."""
        assert _verdier(_tjenester()["ollama"]["ports"]) == ["127.0.0.1:11434:11434"]

    def test_modellen_i_eget_volum_aldri_i_imaget(self):
        """AD-9: modellen ligger i ose-ki-ollama."""
        ollama = _tjenester()["ollama"]
        assert _verdier(ollama["volumes"]) == ["ose-ki-ollama:/root/.ollama"]
        assert "build" not in ollama

    def test_versjonen_er_laast(self):
        """FR-605: Ollama-versjonen foeres i raden. Ville feilet med latest
        eller uten tag, saa versjonen kunne skifte uten at noen visste det."""
        bilde = _verdier(_tjenester()["ollama"]["image"])[0]
        assert re.fullmatch(r"ollama/ollama:\d+\.\d+\.\d+", bilde), bilde

    def test_grafikkortet(self):
        """Svar 1: alltid med grafikkort."""
        tekst = "\n".join(_tjenester()["ollama"]["deploy"])
        assert "driver: nvidia" in tekst and "capabilities: [gpu]" in tekst

    def test_hent_naar_ollama_paa_tjenestenavnet(self):
        miljoe = [l.strip() for l in _tjenester()["hent"]["environment"][1:]]
        assert miljoe == ["OSE_KI_OLLAMA_URL: http://ollama:11434"]

    def test_readme_lover_0_kall_bare_naar_basen_har_kursene(self):
        """Instruksjonen kl. 23:58: README-en sier det samme som utskriften
        fra hentingen, 0 kall bare naar basen har dagens kurs for alle. Story
        3.5i: delen staar i docs/installasjon.md."""
        tekst = _installasjonen()
        modell = tekst.split("<summary>Den lokale modellen for KI-teksten (valgfri)</summary>", 1)[1].split(
            "</details>", 1
        )[0]
        assert "uten nye kall til EODHD" not in modell
        assert "Har basen dagens kurs for alle aksjene, gir det 0 kall til EODHD." in modell
        assert (
            "Mangler noen aksjer dagens kurs, gjør samme kommando et nytt forsøk for dem, og det bruker kall." in modell
        )

    def test_ingen_noekkel_i_compose(self):
        """Gjennomgangen (BH7): ingen variabel i compose utenom adressen."""
        tekst = "\n".join(l for l in _linjer(COMPOSE) if not l.lstrip().startswith("#")).upper()
        for ord_ in ("EODHD", "NOEKKEL", "NØKKEL", "KEY", "TOKEN"):
            assert ord_ not in tekst, ord_
        for navn, felt in _tjenester().items():
            miljoe = [l.strip() for l in felt.get("environment", ["environment:"])[1:]]
            assert all(m.split(":", 1)[0] in ("OSE_DEMO", "OSE_KI_OLLAMA_URL") for m in miljoe), (navn, miljoe)


README = ROT / "README.md"
# Spoersmaal og svar til «Kom i gang», flyttet fra README-en 11.10 kl. 22:32.
HJELP = ROT / "docs" / "hjelp.md"


def _hjelp() -> str:
    return HJELP.read_text(encoding="utf-8")


# Story 3.5f (gruppens svar 25.10 kl. 11:32): overskriften har fått
# «nedlasting og installasjon», og ankeret kom-i-gang staar paa linja over.
KOM_I_GANG = "## Kom i gang: nedlasting og installasjon"

# Story 9.35 (gruppens svar 14.12 kl. 14:05–15:10, `bcc2f20f`): «Kom i gang» har fem
# overskrifter, og tabellen står under den tredje, med den ekte versjonen i første kolonne.
OVERSKRIFTENE_I_KOM_I_GANG = (
    "Den ekte versjonen (anbefalt)",
    "Installasjon av demoen, uten nøkkel",
    "Forskjellen på den ekte versjonen og demoen",
    "KI-teksten",
    "API-nøkler",
)
TABELLOVERSKRIFTEN = "### Forskjellen på den ekte versjonen og demoen"
# Story 9.35 (gruppens svar 14.12 kl. 13:50 og 13:55, `f092764c`): første avsnitt i installasjonen.
ANBEFALINGEN_I_INSTALLASJONEN = (
    "Vi anbefaler at du prøver den ekte versjonen først, med en egen gratis nøkkel fra EODHD. Demoen "
    "trenger ingen nøkkel og viser hovedfunksjonene med faste eksempeldata, også KI-teksten. Den er et "
    "ekstra valg, og veien videre hvis noe ikke virker."
)
# Story 9.35 (gruppens svar 14.12 kl. 12:58, `eabf7369`): siste avsnitt i innledningen.
# Gruppens svar 15.12 kl. 10:19 (steg 1 a): uten «Versjon 1 er ferdig.» først.
SETNINGEN_OM_EKSTRA = "Under «Ekstra» i «Status» finner du det som er utviklet utover briefen."
# Story 9.35 (gruppens svar 14.12 kl. 12:55, `b487e8b1`): bildet øverst i README-en.
TOPPBILDET = "docs/appen/aksjesiden-topp-brfe-demo.png"
# Story 9.35 (instruksjonen kl. 01:21 og samlet1 01:23): linja med lenken til bildesiden, i
# «Kom i gang». Lenken til historikken står når grenen med bildehistorikken er flettet; plassholderen
# [[bildehistorikken: …]] godtas ikke.
# Gruppens svar 14.12 kl. 23:44: «Flere bilder» og linja om den ekte versjonen (samlet 1 av 3,
# `58843c32`) er byttet med én linje, ordrett, med lenken til bildesiden og til delen «Den ekte
# versjonen» der.
BILDER_AV_APPEN = (
    "**Bilder av appen:** [demoen](docs/appen/bilder.md), med oppdiktede selskaper og også på smal skjerm, "
    "og [den ekte versjonen](docs/appen/bilder.md#den-ekte-versjonen), uten tall fra markedet."
)
KVALITETSSIKRINGEN = ROT / "docs" / "kvalitetssikring.md"


def _kjoer_testene() -> str:
    """Delen «Kjør testene selv» i docs/kvalitetssikring.md, fra ankeret kjoer-testene til
    «Hoppes over lokalt». Story 9.35 (gruppens svar 14.12 kl. 01:08–01:23): det som sto under
    «Tester» i README-en, utenom de to kommandoene, står her."""
    tekst = KVALITETSSIKRINGEN.read_text(encoding="utf-8")
    assert tekst.count('<a name="kjoer-testene"></a>\n\n### Kjør testene selv\n') == 1
    return tekst.split('<a name="kjoer-testene"></a>', 1)[1].split("\n### Hoppes over lokalt\n", 1)[0]


def _kom_i_gang() -> str:
    tekst = README.read_text(encoding="utf-8")
    return tekst.split(f"\n{KOM_I_GANG}\n", 1)[1].split("\n## ", 1)[0]


# Story 3.5i (gruppens svar 07.11 kl. 23:26 og 08.11 kl. 11:24): resten av
# «Kom i gang» staar ordrett i docs/installasjon.md, med stiene rettet for
# mappa docs/. Testene som leste delene i «Kom i gang», leser dem der.
def _installasjonen() -> str:
    return installasjonen()


def _blokkene(tekst: str) -> list[tuple[str, str]]:
    """Kodeblokkene i teksten som (spraak, innhold). En blokk uten spraak er
    kommandoer. ```text er det terminalen viser (story 3.4, PR 3)."""
    return re.findall(r"^```(\w*)\n(.*?)^```$", tekst, re.MULTILINE | re.DOTALL)


def _kommandoene() -> list[str]:
    """Hver kommando i kodeblokkene uten spraak i «Kom i gang». Fra PR 3 har
    ingen linje kommentar med #, og testen for det staar for seg. Story 3.5i:
    boksene med kommandoene staar i docs/installasjon.md. Story 9.29 (gruppens
    svar 02.12 kl. 01:19): README-en har ingen boks, men de to kommandoene for
    demoen staar i kodeformat i underpunktet «Med Docker» under «Til faglærer»."""
    return [
        l.strip()
        for spraak, b in _blokkene(_kom_i_gang() + _installasjonen())
        if not spraak
        for l in b.splitlines()
        if l.strip()
    ]


class TestReadme:
    """Story 3.3: «Kom i gang» med Docker foerst og uv som alternativ."""

    def test_dockerfile_setter_variabelen_appen_leser(self):
        """Svar 1: ville feilet hvis Dockerfile ikke satte OSE_I_DOCKER=1, saa
        den tomme siden i containeren viste uv-kommandoen."""
        import app

        miljoe = " ".join(r for i, r in _instruksjoner() if i == "ENV")
        assert f"{app.I_DOCKER}=1" in miljoe

    def test_docker_foerst_og_uv_som_alternativ(self):
        """Rettelsen 05.10 og svaret fra hjelpelaereren. Ville feilet hvis uv
        kom foerst, eller en av kommandoene manglet. Story 3.5i: stegene staar
        i docs/installasjon.md."""
        del_ = _installasjonen()
        # Fra 3.4 PR 3 hentes koden med «Download ZIP», ikke git clone (svar 1 11.10).
        for kommando in (
            "«Download ZIP»",
            "cp .env.example .env",
            "docker compose up --build",
            "http://127.0.0.1:8000",
            "docker compose run --rm hent",
            "docker compose down",
        ):
            assert kommando in del_, kommando
        assert del_.index("docker compose up --build") < del_.index("uv run python src/app.py")

    def test_tjenestene_i_readme_finnes_i_compose(self):
        """Ville feilet hvis README-en viste en tjeneste compose.yaml ikke har."""
        # README-en og docs/hjelp.md, der demo-lag staar fra 22:32. Story 3.5i:
        # og docs/installasjon.md.
        tekst = readme_og_installasjonen() + _hjelp()
        # [\w-], saa demo-lag ikke leses som demo (story 3.4).
        brukt = set(re.findall(r"docker compose run --rm ([\w-]+)", tekst))
        brukt |= set(re.findall(r"docker compose up --build ([\w-]+)", tekst))
        assert {"hent", "demo-lag", "demo"} <= brukt
        assert brukt <= set(_tjenester())

    def test_advarselen_om_down_v_og_basen(self):
        """Story 3.2, svar 3, og AD-7: ville feilet hvis README-en ikke advarte
        mot docker compose down -v, eller sa at basen kan slettes. Story 3.5i:
        advarselen staar i docs/installasjon.md."""
        del_ = _installasjonen()
        assert "**Skriv aldri `docker compose down -v`.**" in del_
        assert "vurderingene kan ikke lages på nytt" in del_
        # Detaljene om volumene staar i docs/hjelp.md fra 22:32.
        hjelp = _hjelp()
        assert "Bruk aldri `docker compose down -v`" in hjelp
        assert "ose-raa" in hjelp and "ose-db" in hjelp
        assert "Basen kan heller ikke slettes og bygges opp igjen" in hjelp

    def test_raadet_om_tidspunkt_uten_flagget(self):
        """Svar 3: README-en raader til kveld paa en boersdag eller helg, og
        viser ikke flagget som slipper forbi tidskontrollen, som kan laase
        dagen. Fra 19.10 heter det --uten-tidskontroll. Grensen var kl. 21
        19.10 (beslutningen 16.10 kl. 21:09) og er kl. 22 fra 20.10 (gruppens
        svar 19.10 kl. 22:19). Det gamle navnet staar heller ikke. Fra 3.3h
        (gruppens svar 20.10 kl. 16:19) er docs/hjelp.md et levende dokument,
        og svaret «Når kan jeg hente?» sier selv timen fra TIDSGRENSE."""
        import fetch_prices

        # Story 3.5i: README-en og docs/installasjon.md.
        tekst = readme_og_installasjonen()
        for flagg in ("--uten-tidskontroll", "--hent-foer-kl-22"):
            assert flagg not in tekst and flagg not in _hjelp(), flagg
        # Gjennomgangen, BH5 og ECH3: tekstene sier hele timer, saa grensen
        # maa vaere en hel time, og timen staar med ordgrense.
        grense = fetch_prices.TIDSGRENSE
        assert grense.minute == 0
        assert re.search(rf"etter kl\. {grense.hour}\b(?![:.]\d)", _installasjonen()) and "helgen" in _hjelp()
        # BH4: bare tidspunktet for hentingen, ikke andre klokkeslett.
        for gammel in (r"etter kl\. 21\b(?![:.]\d)", r"før kl\. 21\b(?![:.]\d)"):
            assert not re.search(gammel, tekst), gammel
        # Gjennomgangen 20.10, BH4 og VG3: hjelpen foelger TIDSGRENSE, og
        # ingen linje i den sier den gamle timen. Story 3.3h: i selve svaret.
        hjelp = _hjelp()
        svar = hjelp.split("### Når kan jeg hente?\n\n", 1)[1].split("\n\n", 1)[0]
        assert svar.startswith(f"Hent etter kl. {grense.hour} og før midnatt på en børsdag."), svar[:80]
        assert f"Før kl. {grense.hour} en børsdag stopper hentingen med 0 kall og sier hvorfor" in svar
        for gammel in (r"etter kl\. 21\b(?![:.]\d)", r"før kl\. 21\b(?![:.]\d)", r"kl\. 21 og 22"):
            assert not re.search(gammel, hjelp), gammel

    def test_du_trenger_versjonene(self):
        """3.3b, punkt e: Docker Desktop slik den er prøvd (spesifikasjonen
        for 3.4, 10.10), Python i imaget fra Dockerfile, at Mac ikke er
        prøvd (svar 3 11.10), og Python for veien uten Docker fra
        pyproject.toml. Story 9.35 (gruppens svar 14.12 kl. 15:20, `29675689`):
        Mac er ikke prøvd, verken med Docker Desktop eller med dobbeltklikket,
        ordrett."""
        trenger = [a for a in _installasjonen().split("\n\n") if a.startswith("**Du trenger**")]
        assert len(trenger) == 1
        trenger = trenger[0]
        assert "Vi prøvde 10.10 med Docker Desktop 4.91.0 (motor 29.8.0, Compose v5.5.1) på Windows" in trenger
        bilde = re.search(r"python:(\d+\.\d+\.\d+)-slim", (README.parent / "Dockerfile").read_text(encoding="utf-8"))
        assert bilde, "fant ikke python-imaget i Dockerfile"
        assert f"imaget bruker Python {bilde.group(1)}" in trenger
        assert "Appen er ikke prøvd på en ekte Mac, verken med Docker Desktop eller med dobbeltklikket." in trenger
        # uv henter Python, så de to avsnittene sier det samme (BH1, ECH).
        assert f"bare [uv](https://docs.astral.sh/uv/), som henter Python {_python_krav()} eller nyere" in trenger
        assert "«Uten Docker, med uv»" in trenger
        assert f"<summary>{UV_PIL}</summary>" in _installasjonen()

    def test_demoen_paa_dagtid_og_helgen_i_steg_8(self):
        """3.3b, punkt d: på dagtid en børsdag er demoen veien for å se appen
        med en gang, og steg 8 og raden «Klar» nevner helgen, slik
        docs/hjelp.md gjør. Ville feilet hvis helgen falt ut av steg 8.

        Story 2.3c (avgjørelsen 21.10 kl. 23:33, U53 og U54): første henting
        går når som helst, og før kl. 22 en børsdag gir den forrige børsdag,
        så demoen er ikke lenger eneste vei på dagtid. Ville feilet hvis
        README-en sa at første henting på dagtid gir dagens kurs, eller at
        man må vente til kvelden.

        Story 9.35: raden «Klar» er gruppens tekst, ordrett. Instruksjonen 14.12
        kl. 00:15 tok ut «som kan startes når som helst» (punkt 16 i
        spesifikasjonen), mockupen 02:00 (`ec26817d`) tok ut bonuskvoten, og
        tiden er målt (svaret kl. 18:35)."""
        topp = _seksjon(VELG_VEI_PIL)
        # Rettet 2026-12-23 (story 2.28, AK3 i gjennomgangen, gruppens svar kl. 13:20): ikke bare første gang.
        assert (
            "Før kl. 22 en børsdag henter den forrige børsdag når den mangler, også første gang, så du ser kursene og "
            "signalet med en gang." in topp
        )
        assert "er demoen veien for å se appen med en gang" not in topp
        klar = [l for l in _tabellen().splitlines() if l.startswith("| Klar |")]
        assert klar == [
            "| Klar | Etter første henting, som skjer når appen startes første gang (ca. 8 minutter). Før kl. 22 "
            "på en børsdag hentes forrige børsdag. Børsdagene før får signalet regnet i ettertid, merket «i "
            "ettertid» og uten KI-tekst | Med en gang |"
        ], klar
        steg8 = _steg("Den ekte versjonen", 8)
        # Rettet 2026-12-23 (story 2.28, AK3 i gjennomgangen, gruppens svar kl. 13:20).
        assert "Før kl. 22, og i helgen, henter den forrige børsdag når den mangler." in steg8
        # Rettet 2026-12-23 (story 2.28, gruppens svar kl. 12:56): hjelpen sier at forrige børsdag hentes før kl. 22
        # når den mangler, ikke bare når basen er tom. Var «når basen er tom, kan du også hente …».
        assert (
            "Du kan også hente på dagtid og i helgen: da henter den siste fullførte børsdag, før kl. 22 en børsdag altså forrige børsdag når den mangler"
            in _hjelp()
        )

    def test_demoen_foerst_og_zip_foer_kommandoene(self):
        """Story 3.3c: demoen står foerst, fordi faglaerer proever den (gruppen
        16.10 kl. 21:16, svarene kl. 21:25). Det snur rekkefoelgen fra 11.10
        kl. 22:32. Story 3.3g (svaret 19.10 kl. 14:46): README-en anbefaler
        demoen for faglaerer og sensor. Demoen virker uten .env. Koden hentes med «Download ZIP»
        foer den foerste kommandoen, ikke med git clone (svar 1 11.10). Het
        test_ekte_versjonen_foerst_og_zip_foer_kommandoene fra 11.10 til 3.3c.
        Ville feilet hvis den ekte versjonen kom foer demoen igjen. Story 3.5i:
        stegene staar i docs/installasjon.md, og README-en har dobbeltklikket.

        Story 9.35 (gruppens svar 14.12 kl. 13:50 og 13:55, `f092764c`, og
        14:05–15:10, `bcc2f20f`): anbefalingen gjelder den ekte versjonen, og
        «Kom i gang» har fem overskrifter. Demoen står fortsatt først i stegene
        for Docker og uv, og Docker-stegene er de samme."""
        del_ = _installasjonen()
        kommandoer = _kommandoene()
        assert kommandoer[0] == "docker compose up --build demo"
        assert del_.index("«Download ZIP»") < del_.index("docker compose up --build demo")
        overskrifter = re.findall(r"^### (.+)$", del_, re.MULTILINE)
        assert overskrifter == ["Mer for den som vil"], overskrifter
        assert re.findall(r"^### (.+)$", _kom_i_gang(), re.MULTILINE) == list(OVERSKRIFTENE_I_KOM_I_GANG)
        docker = '<summary><a name="med-docker-desktop"></a>Med Docker Desktop</summary>'
        staar = '<summary><a name="står-du-fast"></a>Står du fast?</summary>'
        assert (
            del_.index(docker)
            < del_.index('<a name="demoen">')
            < del_.index('<a name="den-ekte-versjonen">')
            < del_.index(staar)
        )
        topp = del_.split(docker, 1)[0]
        assert ANBEFALINGEN_I_INSTALLASJONEN in topp
        assert "Vi anbefaler demoen" not in topp
        assert "Demoen står først i stegene for Docker og uv, fordi den er raskest." in topp
        assert "git clone" not in del_.split(staar, 1)[0]
        demo = _seksjon("Demoen")
        assert "docker compose up --build demo" in demo and "http://127.0.0.1:8000" in demo
        # Story 8.38 (AK16): stripa sier «Demoversjon».
        assert "Demoversjon" in demo and ".env" not in demo

    def test_kommandoene_er_de_samme_som_i_koden_og_compose(self):
        """Story 3.4, PR 2: kommandoene siden viser, finnes i README-en, og
        flagget og profilen README-en bruker, finnes i koden og compose.yaml.
        Ville feilet hvis en av dem ble endret bare ett sted."""
        import app
        import demo

        # Story 3.5i: README-en og docs/installasjon.md.
        tekst = readme_og_installasjonen()
        # Hele linjer i kodeblokkene, ikke bare tekst et sted (VG3).
        kommandoer = _kommandoene()
        for kommando in (app.HENTEKOMMANDO, app.HENTEKOMMANDO_DOCKER, demo.DEMOKOMMANDO):
            assert kommando in kommandoer, kommando
        # Kommandoen siden viser naar demobasen mangler, staar i docs/hjelp.md fra 22:32.
        assert f"`{demo.DEMOKOMMANDO_DOCKER}`" in _hjelp()
        # demo-lag kjoerer det DEMOKOMMANDO kjoerer, i containeren.
        lag = _tjenester()["demo-lag"]["entrypoint"][0].split(":", 1)[1].strip()
        assert lag == '["' + '", "'.join(demo.DEMOKOMMANDO.split()[2:]) + '"]'
        assert demo.DEMOKOMMANDO_DOCKER == "docker compose run --rm demo-lag"
        # Profilene README-en bruker, finnes i compose.yaml.
        profiler = {
            f[0].split(":", 1)[1].strip().strip('[]"')
            for f in (felt.get("profiles") for felt in _tjenester().values())
            if f
        }
        # Ogsaa docs/hjelp.md, der stoppkommandoen for demoen staar (VG).
        brukt = set(re.findall(r"docker compose --profile ([\w-]+)", tekst + _hjelp()))
        # Story 10.2: profilen ki for Ollama.
        assert brukt == {"demo", "ki"} and brukt <= profiler

    def test_uv_med_demo_flagget_som_appen_leser(self, monkeypatch):
        """uv-veien: README-en viser --demo, og det er flagget les_flagg kjenner.
        Story 3.5i: uv-veien staar i docs/installasjon.md."""
        import app

        tekst = _installasjonen()
        flagg = re.findall(r"uv run python src/app\.py (--[\w-]+)", tekst)
        assert flagg == ["--demo"]
        # setenv foerst, ellers lekker bryteren til testene etter (som i test_demo.py).
        monkeypatch.setenv(app.I_DEMO, "0")
        app.les_flagg(flagg)
        assert app.demo_paa()
        assert tekst.index("uv run python src/demo.py") < tekst.index("uv run python src/app.py --demo")

    def test_stoppkommandoen_for_demoen(self):
        """Proeven 10.10 med Compose v5.5.1: docker compose down uten profilen
        stopper ikke demoen. Ville feilet hvis README-en ga docker compose
        down som stoppkommando for demoen, eller CI proevde en annen kommando
        enn README-en viser."""
        demo = _seksjon("Demoen")
        bytte = _detaljer(_installasjonen())["Bytte mellom demoen og den ekte versjonen"]
        for avsnitt in (demo, bytte):
            assert "docker compose --profile demo down" in avsnitt
        assert "`docker compose down` stopper ikke demoen" in bytte
        steg = CI.read_text(encoding="utf-8").split("- name: Demoen med compose", 1)[1].split("- name:", 1)[0]
        assert "docker compose -f $f --profile demo down\n" in steg
        assert "docker compose -f $f up -d --build demo;" in steg
        # Ikke -p: med -p stopper docker compose down ogsaa demoen (proevd 10.10).
        assert "-p $p" not in steg and "docker compose -f $f down\n" in steg

    def test_tallene_om_demoen_er_de_samme_som_i_koden(self):
        """VG7: ville feilet hvis demo.py fikk en annen sluttdato eller et annet
        antall selskaper uten at README-en ble rettet."""
        import demo

        maaneder = (
            "januar",
            "februar",
            "mars",
            "april",
            "mai",
            "juni",
            "juli",
            "august",
            "september",
            "oktober",
            "november",
            "desember",
        )
        dag = demo.SLUTTDATO
        ukedag = ("mandag", "tirsdag", "onsdag", "torsdag", "fredag", "lørdag", "søndag")[dag.weekday()]
        # «Hva er demoen?» staar i docs/hjelp.md fra 22:32.
        tekst = _hjelp()
        assert f"{len(demo.DEMOLISTA)} oppdiktede selskaper" in tekst
        assert f"til {ukedag} {dag.day}. {maaneder[dag.month - 1]} {dag.year}" in tekst
        assert "`ose-demo`" in tekst and "ose-demo" in _blokk(_toppnivaa()["volumes"][1:], 2)

    def test_readme_proeven_har_hver_kommando(self):
        """VG6: §9 i docs/kvalitetssikring.md sier at lista rettes naar
        README-en endres. Ville feilet hvis en kommando i «Kom i gang» manglet
        i tabellen for README-proeven. Fra PR 3 teller bare radene."""
        import demo

        tabell = _proevetabellen()
        for kommando in [*_kommandoene(), demo.DEMOKOMMANDO_DOCKER]:
            assert f"`{kommando}`" in tabell, kommando

    def test_siden_lastes_paa_nytt_etter_hentingen(self):
        """Story 3.4, PR 2: siden oppdateres ikke av seg selv."""
        assert "Last siden på nytt når hentingen er ferdig" in _steg("Den ekte versjonen", 8)

    def test_testene_uten_docker(self):
        """3.3b, punkt c: hvordan testene kjøres på en ren maskin uten Docker,
        med Python-versjonen fra pyproject.toml, og hva man skal se. Ikke et
        fast testtall, som blir usant ved neste story.

        Story 9.35 (gruppens svar 14.12 kl. 01:08–01:23, regel 13-tabellen i
        spesifikasjonen): installasjonen av uv, Python-versjonen og testene som
        hoppes over er flyttet til «Kjør testene selv» i kvalitetssikringen, og
        «Tester» i README-en har bare de to kommandoene. Antallet står etter
        gruppens ord (instruksjonen 00:24), tatt fra en navngitt CI-kjøring, og
        er det samme i README-en og i kvalitetssikringen."""
        tester = README.read_text(encoding="utf-8").split("\n## Tester\n", 1)[1].split("\n## ", 1)[0]
        kjoer = _kjoer_testene()
        assert f"Python {_python_krav()} eller nyere" in kjoer and "`requires-python`" in kjoer
        # Én rekkefølge: uv sync, så uv run pytest, og ingen annen blokk
        # foran (gjennomgangen, BH2). Story 3.3e (svaret 18.10 kl. 20:39):
        # installasjonen av uv for Windows og Mac kommer foerst.
        assert [b.strip() for _, b in _blokkene(tester)] == ["uv sync\nuv run pytest"]
        assert [b.strip() for _, b in _blokkene(kjoer)] == [UV_WINDOWS, UV_MAC]
        assert kjoer.index(UV_MAC) < kjoer.index("kjør `uv sync` og så `uv run pytest`")
        assert "uten Docker" in kjoer and "Alle testene skal bestå" in kjoer
        # Grunnene for det som hoppes over, slik testene sier dem (VG4).
        for grunn in ("time.tzset", "Unix-sokler", "`::1`", "uten git"):
            assert grunn in kjoer, grunn
        assert "hoppes over" in kjoer and "Windows" in kjoer
        # Gruppens svar 14.12 kl. 21:01: README-en sier «over 8600», så tallet stemmer etter
        # hver fletting. Kjøringen i kvalitetssikringen må ha flere enn 8600 i alt.
        assert len(re.findall(r"\bCI kjører over 8600 tester\b", tester)) == 1, tester
        assert not re.search(r"\balle \d+ testene\b", tester), tester
        i_alt = re.findall(r"I CI-kjøringen 49184110208 på main 14\.12.*?(\d+) i alt", kjoer, re.S)
        assert i_alt and int(i_alt[0]) > 8600, i_alt

    def test_forklaringen_i_tester_staar_bak_en_knapp(self):
        """Story 3.3d, punkt d: kommandoene, «Alle testene skal bestå»,
        punktene og setningen om kvalitetssikringen står synlig, og
        forklaringen om testene som hoppes over, står bak knappen «Hvorfor
        hoppes noen over?», som de andre knappene. Ville feilet hvis
        forklaringen sto utenfor knappen.

        Story 9.35 (gruppens svar 14.12 kl. 01:08–01:23, regel 13-tabellen i
        spesifikasjonen): forklaringen og oppsettet er flyttet til «Kjør testene
        selv» i kvalitetssikringen, under hver sin linje i fet skrift, og README-en
        har ingen knapp i «Tester». «men alle kjøres minst ett sted» er tatt ut
        (sprik 2), og at hele settet ble kjørt på PC-en før hver commit, står
        som historikk fra før 07.12 (gruppens svar 07.12 kl. 22:21)."""
        tester = README.read_text(encoding="utf-8").split("\n## Tester\n", 1)[1].split("\n## ", 1)[0]
        assert "<details>" not in tester
        kjoer = _kjoer_testene()
        hoppes = kjoer.split("**Testene som hoppes over, og hvor de kjøres:**", 1)[1].split("**Oppsettet:**", 1)[0]
        for grunn in ("time.tzset", "Unix-sokler", "`::1`", "uten git"):
            assert grunn in hoppes, grunn
        for maskin in ("**På Windows**", "**På Linux og Mac:**", "**På alle maskiner, når noe mangler:**"):
            assert maskin in hoppes, maskin
        assert "Windows PowerShell" in hoppes and "Edge eller Chrome" in hoppes
        assert "Før 07.12 ble hele settet også kjørt på PC-en før hver commit" in kjoer
        assert "CI har fire jobber, ved hver push til `main`" in kjoer
        assert "- Ingen nettkall:" in kjoer.split("**Oppsettet:**", 1)[1]
        assert "](docs/kvalitetssikring.md#kjoer-testene)" in tester
        assert [b.strip() for _, b in _blokkene(tester)] == ["uv sync\nuv run pytest"]
        synlig_setning = (
            "Alle testene skal bestå. Noen hoppes over fordi de gjelder en annen type maskin. Grunnen står i "
            "utskriften når du legger til `-rs`."
        )
        assert synlig_setning in kjoer
        assert kjoer.index(synlig_setning) < kjoer.index("**Testene som hoppes over") < kjoer.index("**Oppsettet:**")
        assert not _blokkene(hoppes), hoppes

    def test_bildene_er_de_tre_fra_gjennomgangen_og_ci_merket(self):
        """Story 3.3: skjermbilder med ekte data publiserer dataene. Regelen
        står i dokumentene: bilder i README-en kommer bare fra
        docs/bilder/readme/ og viser aldri den ekte versjonen (svar 4 11.10,
        regelen 25.09 under story 3.3).

        Story 3.3c (instruksjonen 18.10 kl. 12:23): de tre skjermbildene fra
        gruppens gjennomgang 16.10 står i steg 1, 2 og 4, hvert med alt-tekst
        og en kort tekst under, og CI-merket står øverst (utsatt fra PR #54).
        Ingen av dem viser appen. Story 3.3e: og bildet av oversikten i demoen
        under «Til faglærer», som viser demoen, aldri den ekte versjonen.
        Ville feilet med et bilde til, et bilde uten alt-tekst eller utenfor
        docs/bilder/readme/, eller uten CI-merket.

        Story 3.3f (gruppens svar 18.10 kl. 23:03): bildene av appen, av
        oversikten og aksjesiden i demoen, ligger i docs/appen/ og står i
        knappen «Bilder av appen (demoen)», ikke under «Til faglærer».

        Story 9.35: bildet øverst i README-en er toppen av aksjesiden
        (TOPPBILDET, gruppens svar 14.12 kl. 12:55, `b487e8b1`), ikke toppen av
        oversikten, og bildesiden viser bildene ved 390 px i delen «Smal skjerm,
        390 px» (instruksjonen kl. 01:21)."""
        tekst = README.read_text(encoding="utf-8")
        # Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): bildene av appen staar paa
        # docs/appen/bilder.md, saa den leses sammen med README-en.
        bilder = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", tekst + _bildesiden())
        merket = [b for _, b in bilder if b.endswith("/actions/workflows/tester.yml/badge.svg")]
        assert merket == ["https://github.com/IBE160-2026/G74-lund-osen/actions/workflows/tester.yml/badge.svg"]
        andre = [(alt, b) for alt, b in bilder if b not in merket]
        # Story 3.3e: og bildet av oversikten under «Til faglærer».
        assert sorted(b for _, b in andre) == sorted(
            # Gruppens svar 05.11 kl. 12:14 og 12:20: toppen av oversikten og de nye bildene.
            [
                SKJERMBILDET,
                AKSJESIDEBILDET,
                # Story 9.19 (gruppens svar 17.11 kl. 18:26): bildene ved 390 px vises
                # ikke lenger i README-en. De ligger i docs/appen/mobil/, som linja
                # lenker til (test_mobillinja_lenker_til_mappa_med_bildene_ved_390_px).
                # Story 9.35 (gruppens svar 14.12 kl. 12:55, `b487e8b1`): toppen av aksjesiden
                # erstatter toppen av oversikten øverst, og toppen av oversikten vises ikke
                # lenger (åpent punkt i spesifikasjonen, «Testene som er endret»).
                *(sti for sti in DE_NYE_BILDENE if sti not in BILDENE_PAA_MOBIL and sti != TOPPEN_AV_OVERSIKTEN),
                # Story 9.35 (instruksjonen kl. 01:21): bildene ved 390 px står i delen «Smal
                # skjerm, 390 px» på bildesiden, med stien fra docs/appen/.
                *(sti.removeprefix("docs/appen/") for sti in BILDENE_PAA_MOBIL),
                # Bilderunden 14.12: delen «Den ekte versjonen», med stien fra docs/appen/.
                *(sti.removeprefix("docs/appen/") for sti in BILDENE_AV_DEN_EKTE),
                TOPPBILDET,
            ]
        )
        for alt, sti in andre:
            assert alt.strip(), sti
            # Story 9.35: stiene i delen «Smal skjerm, 390 px» er fra docs/appen/, og
            # bilderunden 14.12: stiene i delen «Den ekte versjonen» også.
            assert (ROT / sti).is_file() or (
                sti.startswith(("mobil/", "ekte/")) and (BILDESIDEN.parent / sti).is_file()
            ), sti
        # Story 3.5i: de tre skjermbildene staar med stegene i
        # docs/installasjon.md, med stien fra docs/, og ingen andre bilder.
        installasjonen = _installasjonen()
        tre = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", installasjonen)
        assert sorted(b for _, b in tre) == sorted(f"bilder/readme/{navn}" for navn in BILDENE.values()), tre
        for alt, sti in tre:
            assert alt.strip(), sti
            assert (ROT / "docs" / sti).is_file(), sti
        # Hvert bilde i sitt steg i «Felles for begge».
        for nummer, navn in BILDENE.items():
            assert f"](bilder/readme/{navn})" in _steg("Med Docker Desktop", nummer), navn
        # Ogsaa HTML-bilder og bilder med referanse (BH7).
        for del_ in (tekst, installasjonen):
            assert "<img" not in del_.lower()
            assert not re.search(r"!\[[^\]]*\]\[", del_)

    def test_teksten_under_hvert_bilde(self):
        """Svar 2 kl. 14:48: teksten under et bilde telles for seg, høyst 25
        ord. Under bildet i steg 4 står at stien blir en annen, men at
        mappenavnet skal stå foran >. Ville feilet hvis et bilde sto uten
        tekst under, eller teksten ble for lang.

        Story 3.5f: ordene telles slik leseren ser dem, med lenketeksten og
        uten adressen bak, som i stegene (svaret 13.10 kl. 23:50). Teksten
        under bildet i steg 2 har den direkte lenken til ZIP-fila."""
        for nummer, navn in BILDENE.items():
            under = _bildetekst(_steg("Med Docker Desktop", nummer), navn)
            assert under, navn
            assert len(re.findall(r"\w+", re.sub(r"\]\([^)]*\)", "]", under))) <= 25, (navn, under)
        assert "Stien blir en annen hos deg, men mappenavnet skal stå foran `>` (`%` på Mac)." in _bildetekst(
            _steg("Med Docker Desktop", 4), BILDENE[4]
        )

    def test_mappestrukturen_nevner_bildene(self):
        """Regel 19: «Mappestruktur» nevner docs/bilder/readme/ og hvert bilde."""
        mappestruktur = README.read_text(encoding="utf-8").split("\n## Mappestruktur\n", 1)[1].split("\n## ", 1)[0]
        assert "`docs/bilder/readme/`" in mappestruktur
        for navn in BILDENE.values():
            assert f"`{navn}`" in mappestruktur, navn
        # Story 3.3e (gjennomgangen, VG4): og bildet av oversikten.
        assert f"`{SKJERMBILDET.rsplit('/', 1)[1]}`" in mappestruktur
        # Story 3.3f (gjennomgangen, VG3 og ECH7): docs/appen/ og begge bildene
        # av appen, i punktet for mappa.
        punkt = next(l for l in mappestruktur.splitlines() if l.startswith("- [`docs/appen/`](docs/appen/)"))
        for sti in (SKJERMBILDET, AKSJESIDEBILDET):
            assert f"[`{sti.rsplit('/', 1)[1]}`]({sti})" in punkt, sti
        # Story 3.3k (spørsmål 6): alle bildene, i rekkefølgen fra README-en, og bildene
        # ved 390 px under docs/appen/mobil/. Ville feilet hvis et bilde manglet, som
        # folg-en-aksje-demo.png før, eller sto med den gamle stien.
        # Bilderunden 14.12: og mappa med bildene av den ekte versjonen til slutt.
        rekkefoelgen = [
            TOPPEN_AV_OVERSIKTEN,
            *BILDENE_I_KNAPPEN,
            MOBILMAPPA,
            *BILDENE_PAA_MOBIL,
            EKTEMAPPA,
            *BILDENE_AV_DEN_EKTE,
        ]
        lenker = re.findall(r"\[`[^`]+`\]\(([^)]+)\)", punkt)
        # Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): og lenken til bildesiden, som har rekkefølgen.
        assert lenker == ["docs/appen/", "docs/appen/bilder.md", *rekkefoelgen], lenker


BILDEFILER = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
# Story 3.3c: skjermbildene fra gruppens gjennomgang 16.10, per steg i
# «Felles for begge».
BILDENE = {1: "engine-running.png", 2: "github-download-zip.png", 4: "powershell-mappa.png"}
# Story 3.4 (godkjent 24.10 kl. 13:43): én tegning og én forhåndsvisning per
# oppdiktet selskap i docs/bilder/investorsider/.
INVESTORSIDENE = (
    "blgt",
    "brfe",
    "fjsb",
    "hvdo",
    "jgrd",
    "kvst",
    "lksv",
    "lstf",
    "mtfj",
    "nlys",
    "sgnt",
    "slvp",
    "trhf",
    "troy",
    "vrds",
)

# Story 3.3e (gruppens svar 18.10 kl. 00:20): bildet av oversikten i demoen,
# tatt etter «Bildet» i spesifikasjonen 3.3b. Filene under bestemmer det
# bildet viser: malene oversikten bygges av, med stilarket (foer 2.7a i <style> i
# _ramme.html), skriftene i src/static/, demodataene og modulene som lager
# tallene og tekstene. Endres en av dem, tas bildet paa nytt og avtrykket
# oppdateres i samme commit (spesifikasjonen 3.3e, «Avgjort»).
# Story 3.3f (gruppens svar 18.10 kl. 23:03): i docs/appen/, mappa for bilder
# og video av appen, bare av demoen.
# Story 2.7a: stilarket staar i src/static/stil.css, ikke i <style> i
# _ramme.html. Det er med i begge avtrykkene, fordi .css er med i
# SKRIFTFILER. Bildene ble tatt paa nytt og var like byte for byte.
SKJERMBILDET = "docs/appen/oversikten-demo.png"
# Story 3.3e (svaret 18.10 kl. 20:39): installasjonen av uv i «Tester», fra
# https://docs.astral.sh/uv/getting-started/installation/.
UV_WINDOWS = 'powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"'
UV_MAC = "curl -LsSf https://astral.sh/uv/install.sh | sh"
# Story 3.3h: pila under «Tester» med installasjonen av uv og tipset.
# Instruksjonen 08.11 kl. 13:00: tydelige overskrifter på de tre pilene.
# Var «Installere uv, og når uv ikke blir funnet» og «Hvorfor hoppes noen
# over?», og punktene sto åpent under «Slik er testene satt opp:».
UV_PILA = "Har du ikke uv? Slik installerer du den"
HOPPES_PILA = "Hvilke tester hoppes over, og hvorfor?"
OPPSETT_PILA = "Slik er testene satt opp: ingen nettkall, ingen ekte data og CI ved hver push"
# Gjennomgangen av 3.3e (BH6, VG1, ECH1-ECH3): ogsaa signalberegningen,
# hjelpetekstene, boersdagene, indeksen og aksjene demoen bygges av, og hver
# delmal (_*.html), saa en ny delmal kommer med. Fra src/static/ bare
# skriftene, ikke OFL.txt eller filer Windows legger der. Merket
# «Eksempeltall» i app.py er med som tekst, ikke hele app.py.
MALENE_BAK_BILDET = (
    "src/demo.py",
    "src/markedsoversikt.py",
    # Story 2.6 og 8.14: justeringsdagene, som markedsoversikt.py importerer.
    "src/justeringsdager.py",
    "src/oversiktsdata.py",
    "src/hovedindeks.py",
    "src/tallformat.py",
    "src/signalberegning.py",
    "src/hjelpetekster.py",
    # Story 8.37c: omvisningen, som app.py importerer.
    "src/omvisning.py",
    "src/boersdag.py",
    "src/indeksdata.py",
    "src/kursdata.py",
    "src/templates/index.html",
    # Story 8.17a: periodevalget over søylene og tabellen.
    "src/perioder.py",
    # Story 2.12: «Dine egne aksjer» og merkene i tabellen.
    "src/valg.py",
    # Story 8.11: de ferdige listene i «Din egen liste».
    "src/ferdige_lister.py",
    # Story 8.11b: utregningen av omsetningen, som ferdige_lister bruker.
    "src/omsetningsregning.py",
    # Story 8.10: «Vis hjelp» i Innstillinger.
    "src/innstillinger.py",
    # Story 10.6: «Børsdagen kort fortalt» under tabellen, med grunnlaget som
    # siden regner og demoteksten om dagen.
    "src/dagsgrunnlag.py",
    "src/demo_ki_dagen.json",
    # Gjennomgangen av 8.38 (TH15): KI-oppsettet og formene det leser bestemmer
    # hvordan «Børsdagen kort fortalt» ser ut.
    "src/ki_oppsett.py",
    "src/ki_formene.py",
    # Story 2.17: demobasen faar signalet regnet i ettertid foer startdagen.
    "src/ettertid.py",
)
# Story 8.0f: ogsaa hjelpeskriptet (.js), som lastes paa begge sidene.
SKRIFTFILER = {".woff", ".woff2", ".ttf", ".otf", ".css", ".js"}
# Svaret 18.10 kl. 21:42: bildet er saa hoeyt at det slutter etter den siste
# raden under «Skilte seg ut», foer «Øvrige aksjer», saa signalstyrken og
# fargene per aksje er med.
# Story 8.3: 1630, fordi knapperaden i stripa skyver tabellen ned. Var 1573.
# Story 8.17a: 1690, fordi periodevalget over hovedindeksen skyver tabellen
# ned. Bunnen av raden er maalt i Edge uten vindu. Var 1630.
# Story 8.2b, a: 1784, fordi søylefeltet er høyere og forklaringen av den
# stiplede linja står under søylene. Maalt paa samme maate. Var 1690.
# Story 8.2b, b: 1772, fordi periodeknappene er 36 px og midtstilt (U37). Var
# 1784.
# Story 8.2b, d: 1838, fordi «Aksjene» og valget «Alle / Min liste» står over
# tabellen (U59). Var 1772.
# Gruppens svar 04.11 kl. 09:58: 1864, fordi forklaringen av lys og mørk søyle
# står under søylene. Maalt paa samme maate. Var 1838.
# Story 8.32 (gruppens svar 03.12 kl. 22:40): 1939, fordi «Slik leser du tabellen» har
# linja «Halvfet og strek», så kortet er 75 px høyere og tabellen står lenger ned. Var 1864.
HOEYDE_PAA_BILDET = 1939
# Story 2.3, kl. 22 fra 20.10: stripa sier kl. 22.15 igjen, ikke 21.15.
# Story 10.5: investorsidene i kursdata.py. Bildet ble tatt på nytt og er
# byte for byte det samme. Avtrykket er av kildefilene, ikke av PNG-en.
# Story 2.7b: hjelpen til Sluttkurs og historikken i hjelpetekster.py. Bildet
# ble tatt på nytt og er byte for byte det samme.
# Story 3.3i (U51): lenken til den ekte versjonen i demolinja i _ramme.html,
# og fargen paa den i stil.css. Bildet ble tatt paa nytt, med samme hoeyde,
# fordi linja fortsatt er én linje i 1280 px.
# Story 3.4c: vurderingene i demo.py fra STARTDAG, og meldingen om en demobase
# fra foer i index.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 2.3c: forrige_boersdag i boersdag.py. Bildet ble tatt paa nytt og
# er byte for byte det samme. Ogsaa etter gjennomgangen av 2.3c (VG11).
# Flettingen av main inn i grenen for 2.3c (22.10 kl. 23:30): kildene fra 3.4c
# og 2.3c sammen, saa avtrykket er regnet paa nytt (instruksjonen kl. 23:29).
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.6: knappen «Børsometer» i stripa, hovedindeksen flyttet til delmalen
# _hovedindeks.html og hjelpen til børsometeret. Bildet ble tatt paa nytt med
# samme hoeyde, og viser den nye knappen.
# Testene for 8.6 b: en aksje uten kurser har ingen lenke i børsometeret,
# i stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av 8.6: rammen, lenkene og hjelpen til børsometeret, og
# teksten om en hovedindeks som ikke kan leses i _hovedindeks.html. Bildet
# ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 23.10 kl. 09:24 (a): gult i børsometeret en dag uten
# vurdering, i hjelpetekster.py. Bildet ble tatt på nytt og er byte for byte det samme.
# Gruppens svar 23.10 kl. 09:24 (b): aksjesiden for en aksje uten kurser, og
# lenkene dit. Bildet ble tatt på nytt og er byte for byte det samme.
# Story 3.4d: fotnoten for «ikke vurdert» i index.html. Bildet er byte for byte det samme.
# Flettingen av main inn i grenen for 3.4d (23.10): kildene fra 8.6 og 3.4d
# sammen, saa avtrykket er regnet paa nytt. Bildet ble tatt paa nytt og er byte
# for byte det samme.
# Story 3.4d b: fotnoten for «ikke vurdert» i delmalen _fotnote_ikke_vurdert.html,
# med den ekte teksten fra 22.10 kl. 23:19. Bildet ble tatt paa nytt og er byte
# for byte det samme.
# Story 3.4e a: demoteksten i fotnoten bare før STARTDAG, i app.py og
# _fotnote_ikke_vurdert.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 3.4e b: setningen om i dag i fotnoten, i app.py og
# _fotnote_ikke_vurdert.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 3.4e a etter svaret 23.10 kl. 19:10: setningen i fotnoten for inneværende
# børsdag, i app.py og _fotnote_ikke_vurdert.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.2a a: ankeret ved kursgrafen i delmalen _perioder.html. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Story 8.2a b: raden uten data i index.html og markedsoversikt.py, og
# hjelpeteksten i hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte
# det samme, fordi raden staar under «Øvrige aksjer».
# Story 8.2a c: symbolene over søylene er lenker, i _hovedindeks.html, stil.css
# og hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.2a d: grunnen med tall i markedsoversikt.py og hjelpetekster.py.
# Bildet ble tatt paa nytt med samme hoeyde. Det er ikke byte for byte det
# samme, men viser de samme radene og tallene.
# Story 8.2a e: én liste når man sorterer, i index.html og markedsoversikt.py.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.2a f: linja om 3 av 3 uten «Bare» i index.html. Bildet ble tatt paa
# nytt med samme hoeyde, og viser linja uten ordet.
# Gjennomgangen av 8.2a 24.10: båndet, sorteringen, kommentaren i
# _hovedindeks.html og hjelpeteksten. Bildet ble tatt paa nytt og er byte for
# byte det samme.
# Story 3.5d b: æ, ø og å i meldingene fra demo.py. Bildet ble tatt paa nytt
# og er byte for byte det samme.
# Story 10.2e: valgt_indeks flyttet fra app.py til hovedindeks.py. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Story 8.6b b: linja «Mål mot børsen» i stil.css og hjelpetekster.py, og
# _hovedindeks.html bare paa oversikten. Bildet ble tatt paa nytt og er byte
# for byte det samme.
# Story 8.6b c: fargetrinnene og rammene i stil.css, og hjelpen i
# hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.6b d: kartet i stil.css og hjelpen i hjelpetekster.py. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Story 8.6b, svaret 26.10 kl. 13:00 (a): rekkefoelgen i kartet og hjelpen i
# hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.6b, svaret 26.10 kl. 13:00 (b): overskriften i feltet i stil.css og
# hjelpen i hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det
# samme.
# Story 8.6b, svarene 26.10 kl. 13:00 (c) og 13:07 (e): tekstnivået i stil.css.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.6b, svaret 26.10 kl. 15:21 (f): tabellen bak «Se tallene som tabell»
# i stil.css og hjelpen i hjelpetekster.py. Bildet ble tatt paa nytt og er byte
# for byte det samme.
# Gjennomgangen av 8.6b 26.10 (BH, ECH): tekstnivået med @container i stil.css.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.0f: hjelpeskriptet, lenken i _ramme.html og feltet i stil.css.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.0f, b: knappen som flytter feltet. Bildet ble tatt paa nytt og er
# byte for byte det samme.
# Gjennomgangen av 8.0f: grensen 1056 px og rettelsene i hjelp.js. Bildet
# ble tatt paa nytt og er byte for byte det samme.
# Story 8.17a: periodevalget i oversikten i app.py, markedsoversikt.py,
# perioder.py, index.html og stil.css. Bildet ble tatt paa nytt med hoeyden
# 1690 og viser knappene over hovedindeksen.
# Story 8.17a b): soeylene og linja foelger perioden i hovedindeks.py og
# _hovedindeks.html, og hjelpen ved «?» over tabellen. Bildet ble tatt paa
# nytt med samme hoeyde og viser «?» ved knappene.
# Gjennomgangen av 8.17a: rettingene i app.py, markedsoversikt.py,
# hovedindeks.py og _hovedindeks.html. Bildet ble tatt paa nytt og er byte
# for byte det samme.
# Svaret 30.10 kl. 10:45 (ECH1, VG5): foerste_kursdag i perioder.py, og
# app.py, hovedindeks.py, markedsoversikt.py, hjelpetekster.py og
# _hovedindeks.html. Bildet ble tatt paa nytt med samme hoeyde og er byte
# for byte det samme.
# Gjennomgangen 30.10: rettingene i app.py, hovedindeks.py, hjelpetekster.py
# og _hovedindeks.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Svaret 30.10 kl. 12:21 (e): hele delen med indeksen foelger tabellens dag, i
# hovedindeks.py, hjelpetekster.py og _hovedindeks.html. Bildet ble tatt paa
# nytt og er byte for byte det samme.
# Gjennomgangen etter svaret kl. 12:21: rettingene i hovedindeks.py og
# _hovedindeks.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.17b, a: Min liste («Sammenlign med») og datoen i raden, i
# app.py, markedsoversikt.py, perioder.py, hjelpetekster.py, index.html,
# _perioder.html og stil.css. Bildet ble tatt paa nytt og er byte for byte
# det samme.
# Story 8.17b, b: periodevalget i børsometeret, i app.py, boersometer.py,
# hjelpetekster.py, boersometer.html og stil.css. Bildet ble tatt paa nytt og
# er byte for byte det samme.
# Story 8.17b, c: lenkene «Alle / Min liste» i index.html, der &amp; ble
# skrevet to ganger. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av 8.17b 03.11: rettingene i app.py, index.html, _perioder.html
# og stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.2b, a: søylene, «Slik leser du tabellen» og hjelpen, i
# hjelpetekster.py, index.html, _hovedindeks.html og stil.css (rettet i 8.2b,
# b: app.py er ikke blant filene). Bildet ble tatt paa nytt med den nye
# hoeyden.
# Story 8.2b, b: periodeknappene og hjelpen, i hjelpetekster.py, _ramme.html
# og stil.css. Bildet ble tatt paa nytt med den nye hoeyden.
# Story 8.2b, c: stil.css. Bildet ble tatt paa nytt og er byte for byte det
# samme.
# Story 8.2b, d: «Aksjene» og valget over tabellen, og tittelen i Min liste, i
# index.html og stil.css. Bildet ble tatt paa nytt med den nye hoeyden.
# Gjennomgangen av 8.2b 04.11: rettingene i hjelpetekster.py, index.html,
# aksje.html og stil.css. Bildet ble tatt paa nytt og er byte for byte det
# samme.
# Gruppens svar 04.11 kl. 09:58: lys og mørk søyle, i app.py, hjelpetekster.py,
# _hovedindeks.html og stil.css. Bildet ble tatt paa nytt med den nye hoeyden.
# Gruppens svar 04.11 kl. 10:01 og 10:04: børsometeret, i hjelpetekster.py og
# stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 10:04: «?» først i periodevalget, i index.html.
# Bildet ble tatt paa nytt med samme hoeyde.
# Gjennomgangen av 8.2b 04.11: rettingene i _hovedindeks.html, hjelp.js og
# stil.css. Bildet ble tatt paa nytt med samme hoeyde.
# Gruppens svar 04.11 kl. 19:21: styrken i boersometeret, i stil.css. Bildet
# ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 19:21, 2: «?» midt paa periodeknappene, i stil.css.
# Bildet ble tatt paa nytt med samme hoeyde.
# Gruppens svar 04.11 kl. 20:53 og 20:56, 1: styrken en annen dag, i
# hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 20:53 og 20:56, 2: «ikke vurdert» i boersometeret, i
# hjelpetekster.py og stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av svarene 04.11 kl. 20:53 og 20:56: grunnen paa nivaa 3 og
# hjelpen, i hjelpetekster.py og stil.css. Bildet ble tatt paa nytt og er byte
# for byte det samme; avtrykket er regnet av kildene, ikke av bildet.
# Gruppens svar 05.11 kl. 09:34, 1: fotnoten for en annen grunn, i
# hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av svar 1 kl. 09:34 (ECH1): fotnoten foelger ruta, i stil.css.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 22:23, 1: store ruter i boersometeret, i
# hjelpetekster.py og stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 22:23, 2: lenken til boersometeret under soeylene, i
# _hovedindeks.html, hjelpetekster.py og stil.css. Bildet ble tatt paa nytt
# med lenken; bunnen av raden er fortsatt 1864 px, maalt i Edge.
# Gruppens svar 04.11 kl. 22:23, 3: hjelpen ved KI-delen, i hjelpetekster.py.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 22:23, 4: ikonene i menyknappene, i _ramme.html og
# stil.css. Bildet ble tatt paa nytt med ikonene; bunnen av raden er fortsatt 1864 px.
# Gjennomgangen av svarene kl. 22:23: hjelpen og lenken uten dag, i
# hjelpetekster.py og _hovedindeks.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 05.11 kl. 14:29, 1: merket i stedet for navnet i en stor gul
# rute, i hjelpetekster.py og stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 05.11 kl. 14:29, 3: «Se dagen i Boersometer» ved én dag, i
# _hovedindeks.html og hjelpetekster.py. Bildet ble tatt paa nytt med «Se dagen»;
# bunnen av raden er fortsatt 1864 px, maalt i Edge.
# Gjennomgangen av svarene 05.11 kl. 14:29: kommentaren om grensen i stil.css og
# hjelpen om 1079 px i hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 10.2i b: hjelpen «Kort fortalt» i hjelpetekster.py sier hva modellen faar.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 10.2i c: hjelpen «Kort fortalt» nevner ordlyden. Bildet ble tatt paa nytt
# og er byte for byte det samme.
# Story 10.2i d: hjelpen «Kort fortalt» sier hva kontrollen stopper. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av 10.2i (andre runde): hjelpetekster.py. Bildet ble tatt paa
# nytt og er byte for byte det samme.
# Gruppens svar 6.11 kl. 09:55, 1: hjelpen «Kort fortalt» i hjelpetekster.py sier
# at aksjen regnes som endringen i tabellen. Bildet ble tatt paa nytt og er byte
# for byte det samme.
# Gjennomgangen av svarene 6.11 kl. 09:55: hjelpen «Kort fortalt» i hjelpetekster.py.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 6.11 kl. 11:15, 2: hjelpen «Kort fortalt» i hjelpetekster.py. Bildet
# ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av svarene 6.11 kl. 11:15 (BH2): hjelpen «Kort fortalt». Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Story 8.2c: stil.css, den smale kursgrafen. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 10.9: stil.css og hjelpetekster.py. Bildet ble tatt paa nytt og er byte
# for byte det samme.
# Gjennomgangen av 10.9: hjelpetekster.py. Bildet ble tatt paa nytt og er byte for
# byte det samme.
# Story 2.16 og 8.20c: boersdag.py, markedsoversikt.py, perioder.py, app.py,
# index.html og hjelpetekster.py. Bildet ble tatt paa nytt med
# DevTools-protokollen og er byte for byte det samme.
# Gjennomgangen av 2.16: boersdag.py, markedsoversikt.py og tilstand.py. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Story 8.20a: _perioder.html, perioder.py, app.py, index.html, stil.css og
# hjelpetekster.py. Bildet ble tatt paa nytt med DevTools-protokollen, med
# datoen, pilene og «Vis dagen» etter periodeknappene.
# Gjennomgangen av 8.20a: perioder.py, _perioder.html, boersometer.html, app.py,
# hjelpetekster.py og aksje.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.20b: stil.css, hjelpetekster.py, graf.py og app.py. Bildet ble tatt paa nytt med
# DevTools-protokollen og er byte for byte det samme.
# Gjennomgangen av 8.20b: stil.css, hjelpetekster.py og app.py. Bildet ble tatt paa nytt
# og er byte for byte det samme.
# Story 3.4h: skriftene for sidene i demoen i src/static/fonts/ og stil.css.
# Bildet ble tatt paa nytt med DevTools-protokollen og er byte for byte det samme.
# Story 2.11: lista fra basen og «ikke i lista» (app.py, lagring_sqlite.py, oversiktsdata.py,
# markedsoversikt.py, aksjedetalj.py, historikk.py, tilstand.py, hjelpetekster.py og 0009).
# Alle bildene ble tatt paa nytt med DevTools-protokollen og er byte for byte de samme,
# ogsaa etter gjennomgangen.
# Story 2.12: «Dine egne aksjer», «Din egen liste» og merkene «Egen» og «Utenfor målingen»
# (index.html, _egne.html, app.py, valg.py, demo.py, hjelpetekster.py og stil.css). Alle
# bildene ble tatt paa nytt med DevTools-protokollen. Min liste og oversikten ved 390 px er
# nye, fordi delene staar der; de andre er byte for byte de samme. Bildet av «Din egen
# liste» er nytt.
# Story 10.6: «Børsdagen kort fortalt» (index.html, app.py, ki_visning.py, hjelpetekster.py,
# stil.css, dagsgrunnlag.py og demo_ki_dagen.json). Alle bildene ble tatt paa nytt med
# DevTools-protokollen. Bare oversikten ved 390 px er ny (3832 px hoey); de andre er byte for
# byte de samme.
# Flettingen av main (10.6) inn i 2.11: avtrykkene er regnet ut paa nytt. Alle bildene ble
# tatt paa nytt med DevTools-protokollen og er byte for byte de samme.
# Story 8.8: prikkene for signaldagene i kursgrafen (aksje.html, graf.py, app.py og stil.css).
# Alle bildene ble tatt paa nytt med DevTools-protokollen. Aksjesiden er ny og 2258 px hoey;
# de andre er byte for byte de samme.
# Flettingen av main (2.11 og 10.6) inn i 8.8: avtrykkene er regnet ut paa nytt. Alle
# bildene ble tatt paa nytt med DevTools-protokollen og er byte for byte de samme.
# Flettingen av 2.11 (med 10.6) inn i 2.12: avtrykkene er regnet ut paa nytt. Alle bildene
# ble tatt paa nytt med DevTools-protokollen. Bare oversikten ved 390 px er ny (4120 px hoey);
# de andre er byte for byte de samme.
# Main (8.8 og bildet av investorsiden) inn i 2.12, med diffen mot main lik endringene
# 2.12 hadde mot 9594043a: avtrykkene er regnet ut paa nytt, og alle bildene ble tatt paa nytt
# med DevTools-protokollen og er byte for byte de samme.
# Story 8.10: knappen «Innstillinger» i stripa og «Vis hjelp» (_ramme.html, _hjelp.html,
# app.py, innstillinger.py og stil.css). Alle bildene ble tatt paa nytt med DevTools-protokollen,
# og alle viser knappen; hoeydene er de samme.
# Flettingen av 2.12 (med main) inn i 8.10: avtrykkene er regnet ut paa nytt. Aksjesiden, oversikten
# ved 390 px og investorsiden er nye med «Innstillinger» i stripa; de andre er byte for byte de samme.
# Story 8.10b: «Vis KI-tekst» i Innstillinger (app.py og innstillinger.py). Alle bildene ble
# tatt paa nytt med DevTools-protokollen og er byte for byte de samme.
# Flettingen av 8.10 (med 2.12 og main) inn i 8.10b: avtrykkene er regnet ut paa nytt. Alle
# bildene ble tatt paa nytt og er byte for byte de samme.
# Story 8.11: filteret på signalet og de ferdige listene (index.html, _egne.html, app.py og stil.css).
# Alle bildene ble tatt paa nytt med DevTools-protokollen. Oversikten, Min liste og «Din egen
# liste» er nye; de andre er byte for byte de samme.
# Flettingen av 2.12 (med main) inn i 8.11: avtrykkene er regnet ut paa nytt. Alle bildene ble tatt
# paa nytt; bare oversikten ved 390 px er ny (4240 px), de andre er byte for byte de samme.
# Flettingen av 8.10b (med svaret kl. 10:23 og main) inn i 8.11: avtrykkene er regnet ut paa nytt.
# Alle bildene ble tatt paa nytt med DevTools-protokollen, med de samme hoeydene. Aksjesiden, toppen av
# oversikten, boersometeret og investorsiden er som i 8.10b, «Din egen liste» som i 8.11, og
# oversikten og Min liste ved 1280 px og oversikten ved 390 px er nye, med filteret og «Innstillinger».
# Story 8.11b: omsetningsregning.py bak bildene, og «Din egen liste» med de ni ferdige listene i
# demoen (1432 px). Alle bildene ble tatt paa nytt; de andre er byte for byte de samme.
# Gjennomgangen av 8.11b: teksten under «Start fra en ferdig liste» er rettet (BH1, VG4), saa «Din
# egen liste» er tatt paa nytt (fortsatt 1432 px); de andre er byte for byte de samme.
# Flettingen av 8.11 (med 8.10b, svaret kl. 10:23 og main) inn i 8.11b: avtrykkene er regnet ut paa nytt,
# og alle bildene er tatt paa nytt med DevTools-protokollen, med de samme hoeydene. «Din egen liste» er
# som i 8.11b (1432 px), og de andre er som i 8.11.
# Story 8.11c: app.py, valg.py, ferdige_lister.py, tallformat.py og folg.html. Avtrykkene er regnet
# ut paa nytt, og alle bildene er tatt paa nytt med DevTools-protokollen, med de samme hoeydene.
# Alle er byte for byte de samme.
# Gjennomgangen av 8.11c: app.py, valg.py og ferdige_lister.py. Avtrykkene er regnet ut paa nytt, og
# alle bildene er tatt paa nytt med DevTools-protokollen og er byte for byte de samme.
# Story 9.10: app.py, ki_tekst.py, ferdige_lister.py og kommentaren i aksje.html. Avtrykkene er
# regnet ut paa nytt, og alle bildene er tatt paa nytt med DevTools-protokollen og er byte for byte
# de samme.
# Gjennomgangen av 9.10: app.py, ki_tekst.py og ferdige_lister.py. Avtrykkene er regnet ut paa nytt,
# og alle bildene er tatt paa nytt med DevTools-protokollen og er byte for byte de samme.
# Flettingen av main (8.11c) inn i 9.10: begge endret app.py og ferdige_lister.py. Avtrykkene er
# regnet ut paa nytt, og alle bildene er tatt paa nytt med DevTools-protokollen og er byte for byte
# de samme.
# Story 2.6 og 8.14: justeringsdagene i oversikten, på aksjesiden og i grafen. Flettingen av main
# (med 2.4) inn i 2.6: avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt.
# Story 8.9: «Vis meg rundt» på hver side (hjelpetekster.py, _ramme.html, _rundtur.html, malene og
# stil.css). Flettingen av main (med 2.4, 2.6, 8.14 og 8.7) inn i 8.9: avtrykkene er regnet ut paa nytt,
# og bildene er tatt paa nytt.
# Story 8.21: avtrykkene er regnet ut paa nytt (stilarket, 0012, notater.py og etterpaa.py). Alle
# bildene ble tatt paa nytt med DevTools-protokollen, med de samme hoeydene, og var byte for byte de samme.
# Flettingen av main (2.4, 2.6 og 8.14) inn i 8.21: avtrykkene er regnet ut paa nytt.
# Flettingen av main (8.7 og 8.9) inn i 8.21: avtrykkene er regnet ut paa nytt.
# Story 8.22: _egne.html, app.py, valg.py, ferdige_lister.py, demo.py, hjelpetekster.py og stil.css.
# Bildet ble tatt paa nytt med DevTools-protokollen og er byte for byte det samme.
# Gjennomgangen av 8.22: ferdige_lister.py, valg.py, stil.css og hjelp.js. Bildet er byte for byte det samme.
# Flettingen av main (med 2.4, 2.6, 8.14, 8.7, 8.9 og 2.13b) inn i 8.22: avtrykkene er regnet ut paa nytt,
# og bildene er tatt paa nytt.
# Tillegg 4 til 8.22 (svaret 10.11 kl. 22:50): stil.css og _egne.html. Bildet er byte for byte det samme.
# Flettingen av main (8.21 og brukertesten 10.11) inn i 8.22: avtrykkene er regnet ut paa nytt, og bildene
# er tatt paa nytt.
# Flettingen av main (8.24) inn i 8.22: avtrykkene er regnet ut paa nytt, og bildene
# er tatt paa nytt.
# Flettingen av main (8.23, del A) inn i 8.22 11.11: avtrykkene er regnet ut paa nytt, og bildene
# er tatt paa nytt.
# Tillegg 3 og 5 til 8.22 (svarene 10.11 kl. 22:44 og 22:55): avtrykkene er regnet ut paa nytt, og
# bildene er tatt paa nytt.
# Flettingen av main (3.6, del C) inn i 8.22 11.11: avtrykkene er regnet ut paa nytt.
# Story 8.25: «Spill av omvisningen» ved «Vis meg rundt» (hjelp.js, _rundtur.html, _ramme.html og
# stil.css). Avtrykkene er regnet ut paa nytt, og bildene med knappen er tatt paa nytt, med samme hoeyder.
# Flettingen av main (8.23) inn i 8.25: avtrykkene er regnet ut paa nytt, og bildene med knappen er tatt paa nytt
# med hoeydene fra 8.23. Etter startAdresse i hjelp.js (gjennomgangen) ble bildene like byte for byte.
# Flettingen av main (8.22, del B, og 3.6, del C) inn i 8.25 11.11: avtrykkene er regnet ut paa nytt,
# og bildene med knappen er tatt paa nytt.
# Gjennomgangen av «Følg en aksje» i 8.25: _ramme.html. Bildene er byte for byte de samme.
# Story 8.26, tilleggene 5–20: avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt.
# Flettingen av main (8.26) inn i 3.7 13.11: avtrykkene er regnet ut paa nytt. Bildene ble tatt
# paa nytt og er byte for byte de samme.
# Story 10.11: «mest av bransjene med minst to aksjer» (ki_dagen.py, hjelpetekster.py og
# demo_ki_dagen.json fra Gemma). Avtrykkene er regnet ut paa nytt, fordi hjelpetekster.py er med bak alle
# bildene, og alle bildene er tatt paa nytt. Bare oversikten ved 390 px er ny, med samme hoeyde; de andre er
# byte for byte de samme (gjennomgangen, BH7).
# Flettingen av main (3.7) inn i 10.11 13.11: avtrykkene er regnet ut paa nytt, og bildene er tatt
# paa nytt. Bare oversikten ved 390 px er ny (teksten om dagen i demoen).
# Story 8.27 med flettingen av main (8.26, 3.7 og 10.11) 13.11: «Mine notater» i raden øverst og panelet
# (_ramme.html, _notatpanel.html, app.py, hjelp.js, hjelpetekster.py og stil.css), og sju knapper på én rad
# fra 1056 px (gruppens svar 13.11 kl. 10:18). Avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt.
# Story 8.19, spoersmaal 8–10: avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt og er byte for byte de samme.
# Flettingen av main (8.27, 3.7 og 10.11) inn i 8.19 13.11: avtrykkene er regnet ut paa nytt. Bildene ble
# tatt paa nytt og er byte for byte de samme.
# Story 8.29: _egne.html, eodhd_demo.html og stil.css, med flettingen av main (8.27 og 10.11) 13.11.
# Avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt: min-liste-demo.png og notatene-brfe-demo.png
# (investorknappen står over «Mine notater») er nye, de andre byte for byte de samme.
# Tillegg 2 til 8.29 (styrken for én dag som tabellen): _brikker.html, _notat.html, aksje.html og stil.css.
# Avtrykkene er regnet ut paa nytt, og de tre bildene med notatene er nye.
# Flettingen av main (8.19) inn i 8.29 13.11: avtrykkene er regnet ut paa nytt.
# Flettingen av main (8.28) inn i 8.29 13.11: avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt.
# Story 3.3k (tillegg 1): linja nederst og UNDER_ARBEID_TEKST i avtrykket; avtrykket er regnet ut paa nytt.
# Story 9.15 (src/dagsgrunnlag.py): avtrykket er regnet ut paa nytt, og bildet er tatt paa nytt og er byte for
# byte det samme.
# Story 9.18: malene, stilen, skriptet og hjelpetekstene er endret (HE2, HE3, HE5, HE8, HE9, HE10,
# HE14, HE16, HE17, HE18). Bildene i docs/appen/ er ikke tatt på nytt i denne storyen (instruksjonen:
# bildene blir i scratchpad), og avtrykkene er regnet ut på nytt. Spørsmål til gruppen i
# spesifikasjonen.
# Story 9.19: bildene er tatt på nytt fra grenen i demoen etter 9.18, så det 9.18 sier om
# bildene over, gjelder ikke lenger. Etter de to trinnene i linja, bruddene i bredden på
# boksen og tabellen på minst 709 px ble alle bildene tatt på nytt igjen, to ganger, og var
# byte for byte de samme.
# Story 9.22: knappen ved et notat med salg heter «Slett notatet, kjøpet og salget» (_notat.html),
# som spørsmålet. Avtrykkene er regnet ut på nytt, og alle de 20 bildene er tatt på nytt i demoen,
# to ganger, byte for byte de samme. notatene-brfe-demo.png, notatene-min-liste-demo.png og
# mobil/notatene-brfe-390-demo.png, som viser knappen, er nye; de andre er byte for byte de samme.
# Avtrykkene er regnet ut fra filene bak bildene slik de står på grenen.
# Story 9.25 (svarene på E1, E2, E4 og E6 i UX-dokumentene): index.html, _egne.html, folg.html,
# ferdig_liste.html, app.py, ki_visning.py og hjelpetekster.py. Avtrykkene er regnet ut på nytt, og
# alle de 20 bildene er tatt på nytt i demoen, to ganger, byte for byte de samme. min-liste-demo.png
# («Min liste» i innledningen) og mobil/oversikten-390-demo.png («Modell: gemma4:e4b, lokal») er nye;
# de andre er byte for byte de samme.
# Gjennomgangen av 9.25 (AA2): teksten i steget for «Notater» (hjelpetekster.py). Avtrykkene er
# regnet ut på nytt, og alle de 20 bildene er tatt på nytt, to ganger, byte for byte de samme.
# Story 9.27 (statusene regner dagen): _egne.html, folg.html, app.py, boersdag.py og markedsoversikt.py.
# Avtrykkene er regnet ut på nytt, og alle de 20 bildene er tatt på nytt i demoen 23.11 og er byte for
# byte de samme, fordi statusen står fast i demoen. Etter svarene 23.11 kl. 22:25 (også aksje.html og
# bekreft_fjern.html) er avtrykkene regnet ut igjen, og de 20 bildene tatt på nytt kl. 22:49–22:52, like.
# Story 9.28 (en egen aksje tatt inn uten kurser): _egne.html, aksje_uten_kurser.html, index.html, app.py,
# valg.py, markedsoversikt.py og hjelpetekster.py. Avtrykkene er regnet ut på nytt, og alle de 20 bildene er
# tatt på nytt i demoen 24.11 kl. 01:01–01:02 og er byte for byte de samme: tilstanden finnes ikke i demoen.
# Story 10.13 (G3 og G4 i kodegjennomgangen av v1): app.py, index.html og stil.css. Avtrykkene er regnet ut på
# nytt, og alle de 20 bildene er tatt på nytt i demoen 30.11, to ganger. Første gang var investorsiden ulik,
# andre gang, kl. 16:50–16:51, var alle byte for byte de samme: demoen har ingen aksje som er tatt ut.
# Story 8.33 («Angre» ved hver aksje som fjernes): _egne.html, app.py og stil.css. Avtrykkene er regnet ut på
# nytt 05.12, også etter kommentaren i _egne.html fra gjennomgangen og teksten FULL_ANGRE i valg.py. Bildene er ikke tatt på nytt: demoen har ingen aksje som fjernes, og HTML-en demoen gir for
# adressene bak bildene, er lik før og etter på alt unntatt versjonen i lenken til stil.css. Den nye regelen
# i stilarket treffer bare skjemaet med «Angre» i kortene, som ikke står i demoen uten et ønske.
# Story 2.27 (bransjen rettes uten ønsker): valg.py. Avtrykkene er regnet ut på nytt 06.12. Bildene er ikke tatt
# på nytt: ingen side, mal eller stil er endret, bare hvilke egne aksjer hentingen retter bransjen for.
# Story 8.34 (aksjene som venter): app.py, markedsoversikt.py, hovedindeks.py, valg.py, stil.css, _egne.html,
# aksje_uten_kurser.html, folg.html og index.html. Avtrykkene er regnet ut på nytt 07.12. Bildene er ikke tatt
# på nytt, etter gruppens svar 07.12 kl. 01:13: de tas til slutt, når omvisningen er godkjent. Til da viser
# bildene av oversikten «7 av 15 aksjer» og «Aksjene 15», mens demoen viser «7 av 14 aksjer», linja «Appen
# følger 15. 1 har ikke tall fredag: 1 mangler kurs.» og «Aksjene» uten tall.
# Etter gruppens svar 07.12 kl. 08:45 (rettingene etter gjennomgangen, også aksje.html): avtrykkene er regnet
# ut på nytt igjen, uten nye bilder: gruppen svarte ja til at bildene viser gamle tall til de tas til slutt.
# Linja i demoen er nå «Tabellen har 15 aksjer. 1 har ikke tall fredag: 1 mangler kurs.»
# Story 8.36 (hoppene lander ved «Aksjene»): index.html, app.py, stil.css og hjelpetekster.py. Avtrykkene er regnet ut på
# nytt 07.12. Bildene er ikke tatt på nytt: i Min liste står «Alle / Min liste» nå rett over tabellen og ikke ved
# overskriften, så bildene av Min liste viser det gamle stedet til bildene tas helt til slutt (gruppens svar
# 07.12 kl. 08:45 på spørsmål 5 i 8.34).
# Story 8.35 (gruppens svar 07.12 kl. 20:55 og 21:00), etter at 8.36 er flettet inn: folg.html, aksje.html, index.html,
# app.py, stil.css og hjelpetekster.py. Avtrykkene er regnet ut på nytt 07.12. Bildene er ikke tatt på nytt: demoen
# har 18 aksjer, og «Følg en aksje» viser søket og lista med «Lista er full», mens bildene viser demoen med 15 til
# de tas helt til slutt (gruppens svar 07.12 kl. 01:13 og 08:45).
# Story 8.35 (gruppens svar 07.12 kl. 23:17, spørsmål 12): aksje.html, app.py og hjelpetekster.py, for setningen om
# demoen i hjelpen ved «Signalet forklart». Avtrykkene er regnet ut på nytt 08.12, og bildene er ikke tatt på nytt.
# Story 8.35 (GT1 i gjennomgangen 08.12): folg.html, der teksten om full liste ikke vises som feil. Avtrykket er
# regnet ut på nytt 08.12, uten nytt bilde.
# Story 8.37a (tenkt kjøp og salg tas bort; gruppens svar 07.12 kl. 22:29 på spørsmål 24): app.py, demo.py,
# etterpaa.py, hjelpetekster.py, lagring_sqlite.py, notater.py, stil.css, _notat.html, _notatpanel.html, aksje.html,
# bekreft_slett_notat.html, folg.html, index.html og innstillinger.html. Avtrykkene er regnet ut på nytt 08.12.
# Bildene er ikke tatt på nytt: bildene av notatene viser dem slik de var før 8.37a, med tenkt kjøp og salg, og
# tas samlet etter 8.37c.
# Story 8.37b (notatkortet, med migreringen 0017; gruppens svar 07.12 kl. 22:29 på spørsmål 24 gjelder også her):
# app.py, demo.py, etterpaa.py, lagring_sqlite.py, notater.py, hjelp.js, stil.css, _notat.html, _notatpanel.html,
# aksje.html, bekreft_slett_notat.html, index.html og 0017_notatlinje.sql. Avtrykkene er regnet ut på nytt 08.12.
# Bildene er ikke tatt på nytt: bildene av notatene viser dem slik de var før 8.37a og 8.37b, uten kortet, og
# tas samlet når 8.37c er bygget.
# Story 8.41 (tilbake-lenken sier hvor man kom fra; gruppens svar 08.12 kl. 16:55 og 17:44): app.py, historikk.py,
# _egne.html, _hovedindeks.html, _investorboble.html, _notat.html, _perioder.html, _ramme.html, aksje.html,
# aksje_uten_kurser.html, bekreft_slett_notat.html, boersometer.html, folg.html, index.html og investorside.html.
# Avtrykkene er regnet ut på nytt 08.12. Bildene er ikke tatt på nytt: bildene av aksjesiden viser lenken øverst
# som «Markedsoversikt» uten vinkel, og tas samlet etter 8.37c (docs/appen/bilder.md).
# Gjennomgangen av 8.41 (M1): kilden til hjelpeteksten «selskap» i hjelpetekster.py. Avtrykkene er
# regnet ut på nytt 08.12, uten nye bilder.
# Rettingene etter gjennomgangen av 8.41: app.py, historikk.py, _perioder.html og en kommentar i stil.css.
# Avtrykkene er regnet ut på nytt 08.12, uten nye bilder.
# Story 8.37c: omvisningen (omvisning.py, som er lagt til i lista, app.py, hjelpetekster.py,
# hjelp.js, stil.css, tallformat.py, markedsoversikt.py og malene). Avtrykkene er regnet ut på nytt
# 08.12 og 09.12 (også etter svaret kl. 01:35 på G1–G19), uten nye bilder; bildene tas samlet når
# gruppen har godkjent omvisningen.
# Story 8.38, PR 1 (merkene i hjelpen): hjelpetekster.py, app.py, stil.css og malene. Avtrykkene er
# regnet ut på nytt 09.12, uten nye bilder; bildene i docs/appen/ tas samlet senere.
# Story 8.38, PR 2 (omvisningen): omvisning.py, app.py, hjelp.js, stil.css og aksje.html. Regnet ut på
# nytt 09.12, uten nye bilder.
# Story 8.38, PR 3 (KI-oppsettet): ki_oppsett.py, _ki_oppsett.html, app.py, dagsgrunnlag.py, stil.css og
# malene. Regnet ut på nytt 09.12, uten nye bilder.
# Story 8.38, PR 4 (tekstene): app.py, hjelpetekster.py, valg.py, ferdige_lister.py, hjelp.js, stil.css og
# malene. Regnet ut på nytt 09.12, uten nye bilder.
# Story 8.38, PR 5 (utseendet med «?»): stil.css og malene. Regnet ut på nytt 09.12, uten nye bilder.
# Story 8.38, PR 2: omvisning.py etter gruppens svar 10.12 kl. 11:40 på spørsmål 46, flettet inn i
# PR 3. Var 1d7526d8.... Regnet ut på nytt 10.12, uten nye bilder.
# Story 8.38, PR 3: ki_oppsett.py, app.py og index.html etter gruppens svar 10.12 kl. 11:40 på
# spørsmål 45. Var ed8dfd13.... Regnet ut på nytt 10.12, uten nye bilder.
# Linjene om spørsmål 45 og 46 over er flettet inn i PR 4 10.12. Var 730e9c17... i PR 4.
# Story 8.38, PR 4: valg.py etter gruppens svar 10.12 kl. 11:40 på spørsmål 46. Var 21a78dce....
# Regnet ut på nytt 10.12, uten nye bilder.
# Linjene om spørsmål 43–46 over er flettet inn i PR 5 10.12. Var 34b52dd2... i PR 5.
# Story 8.38, PR 4: valg.py etter gruppens svar 10.12 kl. 15:36 (forklaringen ved «Utenfor
# målingen»). Var fc7f5fd4.... Regnet ut på nytt 10.12, uten nye bilder.
# Story 8.38, PR 2: omvisning.py etter gruppens svar 10.12 kl. 11:40 på spørsmål 46. Var b013e71a....
# Story 8.38, PR 2: omvisning.py etter gruppens svar 10.12 kl. 15:36 (forklaringen ved «Utenfor
# målingen»). Var 7d4a786c.... Regnet ut på nytt 10.12, uten nye bilder.
# Story 8.38, PR 3: PR 2 med svaret 10.12 kl. 15:36 og main flettet inn 10.12, regnet ut på nytt, uten nye
# bilder. Var db80e882....
# Story 8.38, PR 4: PR 3 med svaret 10.12 kl. 15:36 og main flettet inn 10.12, regnet ut på nytt, uten nye
# bilder. Var b57ea9dc....
# Story 8.38, PR 5: PR 4 med svaret 10.12 kl. 15:36 og main flettet inn 10.12, regnet ut på nytt, uten nye
# bilder. Var 894f935c....
# Story 8.39, kursgrafen: regnet ut på nytt 10.12, uten nye bilder. Var 376b84ba....
# Story 8.39, graftittelen: regnet ut på nytt 10.12, uten nye bilder. Var 963bc74e....
# Story 8.39, omvisningen: regnet ut på nytt 10.12, uten nye bilder. Var b478c629....
# Story 8.39, demoen: regnet ut på nytt 10.12, uten nye bilder. Var 21eb4051....
# Story 8.39, Børsometer: regnet ut på nytt 10.12, uten nye bilder. Var 119f032f....
# Story 8.39, hjelpen ved grafen uten setningen om T, B og I: regnet ut på nytt 10.12, uten nye bilder. Var e08c49ef....
# Story 8.39, B-navnet og den gule streken foran «Grense (Interesse)» (T2 og svaret kl. 11:30): regnet ut på nytt 11.12, uten nye bilder. Var 1c37414d....
# Story 8.39, overskriften på Børsometer bare som setning i steg 22 og hjelpen (T6): regnet ut på nytt 11.12, uten nye bilder. Var 01b02034....
# Story 8.39, merkebokstaven og datoen i lappen i 12 px (T7): regnet ut på nytt 11.12, uten nye bilder. Var 48678518....
# Story 8.39, krever på radene for T, B, I og den mørke streken i steg 15 (ECH5): regnet ut på nytt 11.12, uten nye bilder. Var 75c64a79....
# Story 8.39, tallene i raden for positiv fra tall() (ECH6): regnet ut på nytt 11.12, uten nye bilder. Var 8e1ed30b....
# Story 8.39, en demobase uten justeringsdagen er gammel (ECH4): regnet ut på nytt 11.12, uten nye bilder. Var 91d969e3....
# Story 8.39, kommentaren til OVERSKRIFT i perioder.py (BL12): regnet ut på nytt 11.12, uten nye bilder. Var 099a7a37....
# Story 8.39, boksen øverst i steg 15 (spørsmål 20, svaret kl. 13:45): regnet ut på nytt 11.12, uten nye bilder. Var ced66252....
# Story 8.39, steg 15 delt i to og stegene etter med ett nummer til (spørsmål 21, svaret kl. 14:25): regnet ut på nytt 11.12, uten nye bilder. Var 01efe09e....
# Story 8.42, dag for dag og grensen bakover: regnet ut på nytt 10.12, uten nye bilder. Var 1c37414d....
# Story 8.42, datofeltet viser dagen med en gang: regnet ut på nytt 10.12, uten nye bilder. Var 1e2dcb5b....
# Story 8.42, U144, U142 og egne aksjer: regnet ut på nytt 10.12, uten nye bilder. Var 45610c16....
# Story 8.42, ordlista: regnet ut på nytt 10.12, uten nye bilder. Var 27d9aca0....
# Story 8.42, rettingene etter hele kodesettet: regnet ut på nytt 10.12, uten nye bilder. Var 55fbbd22....
# Story 8.42, steg 18 (steg 17 før 8.39 delte steg 15) med smalere boks og ringen ved «… samlet» (spørsmål 27): regnet ut på nytt 11.12, uten nye bilder. Var 1470bdb6....
# Story 8.42, Blandet i omvisningen og «Følg en aksje» etter ordlista (spørsmål 25): regnet ut på nytt 11.12, uten nye bilder. Var fcda8d78....
# Story 8.42, kortene for sjekkene etter ordlista (spørsmål 26): regnet ut på nytt 11.12, uten nye bilder. Var c98e0ba2....
# Story 8.42, main med 8.39 (#214, 12030488) flettet inn 11.12: regnet ut på nytt, uten nye bilder. Var 56ad0b41... på main og c78f6278... på grenen.
# Story 8.42, tillegg A og B: merkene og ikonene i boksene, og kildelinja: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var e7190d3a....
# Story 8.42, tillegg C: datoen i graftittelen og «Kurs (justert)»: regnet ut på nytt 11.12, uten nye bilder. Var c15427ec....
# Story 8.42, tillegg F: «Til ‹måned›» på linja med pilene: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var b24a821d....
# Story 8.42, tillegg D: «Mer om grafen» i rader: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var 42c8b7e6....
# Story 8.42, rettingene etter testene for tilleggene: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var 9625a698....
# Story 8.42 (spørsmål 31, gruppens svar 11.12 kl. 20:20): linja over KI-teksten og «Om sjekkene». Var f46b98c9....
# Story 8.42 (spørsmål 35, gruppens svar 11.12 kl. 20:20): «justert for utbytte og splitt» i etiketten til grafen. Var 5d7cb907....
# Story 8.42 (CI): variablene i den ene :root-regelen og velgerne for «Mer om grafen» skrevet ut. Var ac82e30c....
# Story 8.42, gjennomgangen 11.12, L4 (hjelpen «Kurs (justert)» nevner splitten): regnet ut på nytt 12.12, uten nye bilder. Var c680d110....
# Story 8.42, gjennomgangen 11.12, L5 («snittet de siste … børsdagene» i omvisningen): regnet ut på nytt 12.12, uten nye bilder. Var 1e39a785....
# Story 8.42, gjennomgangen 11.12, L6 (forklaringen over kalenderen som rader): regnet ut på nytt 12.12, uten nye bilder. Var 3982855d....
# Story 8.42, gjennomgangen 11.12, L7 (raden for hver tekst etter «–» over kalenderen): regnet ut på nytt 12.12, uten nye bilder. Var eb3bfdea....
# Story 8.42, gjennomgangen 11.12, T2 (kravene fra FR-202 i «Mer om grafen»): regnet ut på nytt 12.12, uten nye bilder. Var bc4f4bd2....
# Story 8.42, gjennomgangen 11.12, T5 (ordlista og vakten: «vanlig» for «median», «ga +1» for «pekte opp»): regnet ut på nytt 12.12, uten nye bilder. Var c184c72b....
# Story 8.43, filteret i tre nivåer (AK1–AK5): regnet ut på nytt 12.12, uten nye bilder. Var bd000276....
# Story 8.43, linja under «Målt omsetning» og hjelpen om nivåene (AK8, AK9): regnet ut på nytt 12.12, uten nye bilder. Var ac9583f5....
# Story 8.43, Vikvåg Forbruk med 4,0 MNOK i demoen (AK11): regnet ut på nytt 12.12, uten nye bilder. Var 340cda22....
# Story 8.43, gjennomgangen 12.12, L3 (OMSETNINGSFILTER er tatt bort): regnet ut på nytt 12.12, uten nye bilder. Var cf49cee6....
# Story 8.43, gjennomgangen 12.12, L1 (hel_mnok i linja og hjelpen): regnet ut på nytt 12.12, uten nye bilder. Var 945cb53a....
# Story 8.43, gjennomgangen 12.12, L2 (den nedre grensen mellom 0 og 32): regnet ut på nytt 12.12, uten nye bilder. Var 62a191d8....
# Story 8.43, gjennomgangen 12.12, BL11 (32 MNOK i hjelpen om nivåene): regnet ut på nytt 12.12, uten nye bilder. Var 4eb9f411....
# Story 8.43, gjennomgangen 12.12, L10 (kommentaren over DEMOBOERSEN): regnet ut på nytt 12.12, uten nye bilder. Var 68e5f4ed....
# Story 8.48, rekkefølgen i to deler og tekstene uten «trykk» (omvisning.py): regnet ut på nytt 14.12, uten nye bilder. Var 1945860e....
# Story 8.48, delene, valgsteget, knappene, valget under «Omvisning», laget over siden og de tre gangene (hjelp.js og stil.css): regnet ut på nytt 14.12, uten nye bilder. Var fbf79c88....
# Story 8.48, selvåpningen slutter bare etter «Utforsk selv» eller «Fortsett til del 2» (svaret 14.12 kl. 01:08): regnet ut på nytt 14.12, uten nye bilder. Var fff48870....
# Story 8.48, gjennomgangen 14.12, M2 (b): lyttere i fangstfasen i stedet for laget over siden (hjelp.js og stil.css): regnet ut på nytt 14.12, uten nye bilder. Var 383e0cb5....
# Story 8.48, gjennomgangen 14.12, L1: fokus til knappene etter Tab og Shift+Tab (hjelp.js): regnet ut på nytt 14.12, uten nye bilder. Var 417c80e9....
# Story 8.48, gjennomgangen 14.12, L4: aria-modal false i steg 3 (hjelp.js): regnet ut på nytt 14.12, uten nye bilder. Var e21094e1....
# Story 8.48, gjennomgangen 14.12, L6: «‹ Min liste» i steg 22 (omvisning.py): regnet ut på nytt 14.12, uten nye bilder. Var fb40720a....
# Story 8.48, gruppens svar 14.12 kl. 10:50, spørsmål 11: avslutt til høyre (stil.css): regnet ut på nytt 14.12, uten nye bilder. Var 85698c0a...
# Story 8.48, gruppens svar 14.12 kl. 10:50, spørsmål 10: nøklene for hver versjon fra 8.44 (hjelp.js, app.py og _ramme.html): regnet ut på nytt 14.12, uten nye bilder. Var 4c63984c...
# Omvisningen, steg 1 og 2 (gruppens svar 14.12 kl. 12:50, omvisning.py): regnet ut på nytt 14.12, uten nye bilder. Var 899ff502...
# Story 8.46, den nyeste lista over Oslo Børs (hjelpetekster.py): regnet ut på nytt 13.12, uten nye bilder. Var 1945860e....
# Story 8.46, lista hentes når den mangler (valg.py): regnet ut på nytt 13.12, uten nye bilder. Var a3efbc8a....
# Story 8.46, teksten når lista over Oslo Børs er tom (app.py, folg.html og _egne.html): regnet ut på nytt 13.12, uten nye bilder. Var 66357926....
# Story 8.46, treff fra starten først i søket (ferdige_lister.py, app.py og hjelp.js): regnet ut på nytt 13.12, uten nye bilder. Var b35c933b....
# Gjennomgangen av 8.46, T10 (datoen for lista over Oslo Børs bare i den ekte versjonen, hjelpetekster.py og app.py): regnet ut på nytt 14.12, uten nye bilder. Var 12cb1752....
# Fletting av main med 8.51 og 8.48 inn i 8.46 (hjelpetekster.py, valg.py, app.py, folg.html, _egne.html, ferdige_lister.py og hjelp.js fra 8.46): regnet ut på nytt 14.12, uten nye bilder. Var 899ff502....
# Gjennomgangen av 8.46, T5: hjelpen følger tabellen uten en lagret liste (hjelpetekster.py, boerslista.py og app.py): regnet ut på nytt 14.12, uten nye bilder. Var 51694582....
# Fletting av main med #222 inn i 8.46 (omvisning.py fra #222, boerslista.py, hjelpetekster.py og app.py fra 8.46): regnet ut på nytt 14.12, uten nye bilder. Var 559a2514....
# Fletting av main med #224 (U140, stil.css og hjelp.js) inn i 8.46: regnet ut på nytt 14.12, uten nye bilder. Var 80d23b22...
# «Din egen liste» i begge versjonene (gruppens svar 14.12 kl. 15:10, _egne.html og stil.css): regnet ut på nytt 14.12, uten nye bilder; bildene tas i bilderunden (svaret kl. 15:05). Var 0e9afa71...
# Story 8.52, knappene i månedsvalget med fast bredde (gruppens svar 15.12 kl. 08:52 og 08:55, stil.css): regnet ut på nytt 15.12, uten nye bilder. Var d891bb71....
# Story 4.4, reserveteksten og promptversjon 8 og dag-4 (gruppens svar 18.12 kl. 22:45 og 22:47; filene i src/ som storyen endrer): regnet ut på nytt 18.12, uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 8ce0bc49....
# Story 4.4, dag-5 og setningen om reserveteksten i hjelpen (gruppens svar 20.12 kl. 18:55, a, c og d; ki_dagen.py, demo_ki.py, hjelpetekster.py, app.py og malene): regnet ut på nytt 20.12, uten nye bilder, fordi demoen viser dagteksten fra dag-3 og setningen bare står i den ekte versjonen. Var 7d8bcb72....
# Story 2.29, AHTS i BRANSJE (ferdige_lister.py, gruppens svar 19.12 kl. 20:00): regnet ut på nytt 19.12 på main, uten nye bilder. Var 8ce0bc49....
# Fletting av main med 2.29 (d11a955f) inn i 4.4 (ferdige_lister.py fra 2.29, og filene 4.4 endrer): regnet ut på nytt 20.12, uten nye bilder. Var 33c99fc3... på 4.4 og 353101b8... på main.
# Story 8.53, «De 18 mest omsatte» og linja om Min liste, med rettingene etter gjennomgangen (gruppens svar 20.12 kl. 21:20, 21:23, 23:34 og 23:40; ferdige_lister.py, valg.py, dagsgrunnlag.py, ki_oppsett.py, app.py, hjelpetekster.py, _ki_oppsett.html og ferdig_liste.html): regnet ut på nytt 20.12 etter rettingene, uten nye bilder; bildene tas i neste bilderunde (issues.md). Var 8115665d....
# Story 8.54, de små rettingene etter 4.4 (gruppens svar 20.12 kl. 21:57, d, e, f, g og h; tallformat.py, ki_oppsett.py, ferdige_lister.py, app.py, index.html, ferdig_liste.html og stil.css): regnet ut på nytt 21.12 etter g og h, uten nye bilder; bildene tas i neste bilderunde (issues.md). Var 0ffc6cae....
# Story 8.54, rettingene etter gjennomgangen og svaret om innledningen (gruppens svar 21.12 kl. 17:31 og 17:51; app.py, ki_dagen.py, ki_oppsett.py, ferdig_liste.html og stil.css): regnet ut på nytt 21.12 til slutt, etter alle rettingene (AK1), uten nye bilder; bildene tas i neste bilderunde (issues.md). Var f812f113....
# Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var d560ab3c... på 2df332d6.
# Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var 2e810c4c....
# Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var e96958f9....
# Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 3b650cfb....
# Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var c25140bf... på a7cc1ca7.
# Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 95c4f601....
# Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var c46e8cad....
# Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css og hjelpetekster.py). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag» på aksjesiden. Var dbc68f28....
AVTRYKK_BAK_BILDET = "a6113a9824c332a9bb909152e09027ab3bda04677e1660f22dd4abd1b88bf935"
SLIK_TAS_BILDET = (
    "Oversikten er endret, så skjermbildet viser noe annet enn demoen. Ta "
    f"{SKJERMBILDET} på nytt etter «Bildet» i spesifikasjonen 3.3b: demobasen i en "
    "midlertidig mappe (lagring_sqlite.BASE_STI dit), OSE_DEMO=1, waitress på en "
    "ledig port, og msedge --headless --disable-gpu --hide-scrollbars "
    f"--window-size=1280,{HOEYDE_PAA_BILDET} med egen --user-data-dir. Bildet skal slutte "
    "etter den siste raden under «Skilte seg ut», før «Øvrige aksjer»: mål bunnen av "
    "den raden og endre HOEYDE_PAA_BILDET hvis den har flyttet seg. Oppdater så "
    "AVTRYKK_BAK_BILDET til {avtrykk} i samme commit."
)

# Story 3.3f (gruppens svar 18.10 kl. 23:03): aksjesiden for KVST i demoen,
# med grafen og KI-teksten, tatt med samme fremgangsmaate som oversikten.
# Filene under bestemmer det bildet viser: malen og delmalene, skriftene,
# demodataene med KI-tekstene, og modulene som lager tallene, grafen og
# tekstene. Hele app.py er med, fordi ruta bygger siden der.
# Story 10.2e, gruppens svar 24.10 kl. 23:23 (b): teksten for KVST ble stoppet
# igjen, saa bildet viser BRFE, en demoaksje der KI-teksten besto. Var KVST.
AKSJESIDEBILDET = "docs/appen/aksjesiden-brfe-demo.png"
FILENE_BAK_AKSJESIDEN = (
    "src/app.py",
    "src/aksjedetalj.py",
    "src/graf.py",
    # Story 2.6 og 8.14: justeringsdagene i kortet og grafen.
    "src/justeringsdager.py",
    "src/perioder.py",
    "src/ki_visning.py",
    # Story 8.38 (AK33-AK37): KI-oppsettet og formene det leser.
    "src/ki_oppsett.py",
    "src/ki_formene.py",
    "src/kilogg.py",
    "src/demo.py",
    "src/demo_ki.py",
    "src/demo_ki_tekster.json",
    # Story 2.12: å velge og bytte aksjer.
    "src/valg.py",
    # Story 8.11: de ferdige listene.
    "src/ferdige_lister.py",
    # Story 8.11b: utregningen av omsetningen, som ferdige_lister bruker.
    "src/omsetningsregning.py",
    # Story 8.10: «Vis hjelp» i Innstillinger.
    "src/innstillinger.py",
    # Story 10.6: teksten om dagen i demoen, og grunnlaget webserveren regner.
    "src/demo_ki_dagen.json",
    "src/dagsgrunnlag.py",
    "src/markedsoversikt.py",
    "src/oversiktsdata.py",
    "src/hovedindeks.py",
    "src/indeksdata.py",
    "src/tallformat.py",
    "src/signalberegning.py",
    "src/hjelpetekster.py",
    # Story 8.37c: omvisningen, som app.py importerer.
    "src/omvisning.py",
    "src/boersdag.py",
    "src/kursdata.py",
    "src/tilstand.py",
    "src/vurderingsdata.py",
    # Story 2.7b: historikken nederst paa aksjesiden.
    "src/historikk.py",
    # Story 10.2e (svaret 25.10 kl. 00:51): setningen om dagene under KI-teksten.
    "src/dagene.py",
    "src/templates/aksje.html",
    # Gjennomgangen (BH1, ECH1): lagringslaget som leser det siden viser, og
    # skjemaet demobasen lages med.
    "src/lagring_sqlite.py",
    "src/migrering.py",
    # Story 8.3: porten for Min liste, som lagring_sqlite importerer.
    "src/minliste.py",
    # Story 8.21: porten for notatene, som lagring_sqlite importerer, og «Etterpå».
    "src/notater.py",
    "src/etterpaa.py",
    # Story 3.4h: app.py importerer sidene for selskapene i demoen.
    "src/investorsider.py",
    # Story 2.17: signalet regnet i ettertid, som demo.py bruker.
    "src/ettertid.py",
    # Story 8.46: teksten når lista over Oslo Børs er tom, som app.py importerer.
    "src/boerslista.py",
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:27): kvotefila, som app.py leser for kallene.
    "src/kvotefil.py",
    *sorted(p.relative_to(ROT).as_posix() for p in (ROT / "src" / "migrasjoner").glob("*.sql")),
)
# Moduler appen og demoen importerer, men som ikke lager noe aksjesiden viser:
# lagring_sqlite henter DATA_KATALOG fra lagring_fil, som importerer eodhd.
# Story 8.6: boersometer.py bygger bare børsometeret.
IKKE_BAK_AKSJESIDEN = {"src/lagring_fil.py", "src/eodhd.py", "src/boersometer.py"}
# Bildet er saa hoeyt at grafen, som staar under KI-teksten, er med til bunnen.
# Story 8.3: 1872 med knapperaden i stripa. Var 1816.
# Story 10.2e, rettingen etter gruppens svar 24.10 kl. 21:49: teksten for KVST
# ble stoppet av kontrollen, og feltet sier at den ikke ble vist. Grafen
# slutter da ved 1827, maalt i Edge uten vindu. Var 1872.
# Story 10.2e, gruppens svar 24.10 kl. 23:23: bildet viser BRFE med KI-teksten,
# og grafen slutter ved 1872, maalt i Edge uten vindu. Var 1827.
# Story 10.2e, gruppens svar 25.10 kl. 00:51: setningen om dagene under
# KI-teksten, og en lengre tekst for BRFE. Grafen slutter ved 1934. Var 1872.
# Story 10.2g, gruppens svar 25.10 kl. 19:54 og 19:56: en kortere tekst for
# BRFE. Grafen slutter ved 1894, maalt i Edge uten vindu. Var 1934.
# Story 8.2b, b: grafen (figure) slutter ved 1882, fordi periodeknappene er
# 36 px (U37). Maalt i Edge uten vindu. Var 1894.
# Story 8.2b, c (U66): KI-teksten står etter grafen, saa bildet slutter ved
# bunnen av setningen om dagene (p.dagene) under KI-teksten, og har baade
# grafen og teksten. Maalt i Edge uten vindu. Var 1882.
# Gruppens svar 04.11 kl. 09:58: 2198, fordi «?» ved «Ga» og «Målt mot» står i
# alle tre sjekkortene. Maalt paa samme maate. Var 2192.
# Story 10.2i, promptversjon 4: KI-teksten for BRFE har en setning til om
# dagen, og bunnen av p.dagene er 2224,5 px, maalt i Edge uten vindu og
# rundet opp. Var 2198.
# Story 10.2i, gruppens svar 5.11 kl. 19:13 og 23:36: setningen om samme dag
# (p.samme-dag) staar under setningen om dagene, saa bildet slutter ved bunnen
# av den, 2260,5 px maalt i Edge uten vindu og rundet opp. Var 2225.
# Story 10.2i b: demotekstene laget paa nytt uten setningen om dagen, saa
# teksten for BRFE er én linje kortere. Bunnen av p.samme-dag er 2234,2 px,
# maalt paa samme maate. Var 2261.
# Story 10.2i c: teksten for BRFE har ordlyden om hovedindeksen, saa den er én
# linje lengre. Bunnen av p.samme-dag er 2260,5 px, maalt paa samme maate. Var 2235.
# Story 10.9, del C: rammen «Signalet forklart» har appens setninger først og
# KI-teksten sist, saa bildet slutter ved bunnen av rammen (section.ki), 2344,5 px
# maalt i Edge uten vindu og rundet opp. Var 2261.
# Story 8.20a: 2300, fordi fotnoten under summen og fotnotene etter grafen er
# flyttet, og rammen har linja nederst. Maalt med DevTools-protokollen. Var 2345.
# Story 3.4h: 2258, fordi fotnoten om NewsWeb mellom grafen og rammen er borte
# (boblen står nederst). Bunnen av rammen er 2257,5 px, maalt med
# DevTools-protokollen og rundet opp. Var 2300.
HOEYDE_PAA_AKSJESIDEN = 2258
# Story 2.3, kl. 22 fra 20.10: stripa sier kl. 22.15 igjen, ikke 21.15.
# Story 10.5: lenken til investorsiden står under grafen, ved 1980 px målt i
# Edge uten vindu, så bildet, som slutter ved bunnen av grafen (1872 px), ble
# byte for byte det samme da det ble tatt på nytt. Avtrykket er sha256 av
# kildefilene bak bildet, ikke av PNG-en, så det er nytt (gjennomgangen, BH11).
# Story 2.7b: historikken står nederst, under avsnittet om investorsiden, og
# bildet ble byte for byte det samme da det ble tatt på nytt.
# Story 3.3i (U51): lenken i demolinja. Bildet ble tatt på nytt, med samme
# høyde, fordi grafen slutter på samme sted.
# Story 3.4c: vurderingene i demo.py fra STARTDAG, og meldingen om en demobase
# fra før i app.py. Bildet ble tatt på nytt og er byte for byte det samme.
# Gjennomgangen av 3.4c (BH1): sjekken av en gammel demobase ogsaa der den ekte
# skal ligge, i app.py. Bildet er byte for byte det samme.
# Story 2.3c: forrige_boersdag i boersdag.py og foerste_dag i lagrene i
# lagring_sqlite.py. Bildet ble tatt på nytt og er byte for byte det samme.
# Også etter gjennomgangen av 2.3c (BH4, VG11).
# Flettingen av main inn i grenen for 2.3c (22.10 kl. 23:30): kildene fra 3.4c
# og 2.3c sammen, saa avtrykket er regnet paa nytt (instruksjonen kl. 23:29).
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.6: knappen «Børsometer» i stripa, og ruta og hjelpen til
# børsometeret i app.py og hjelpetekster.py. Bildet ble tatt på nytt med
# samme høyde, og viser den nye knappen.
# Testene for 8.6 b: en aksje uten kurser har ingen lenke i børsometeret,
# i app.py. Bildet ble tatt på nytt og er byte for byte det samme.
# Gjennomgangen av 8.6: ruta for børsometeret i app.py og hjelpen i
# hjelpetekster.py. Bildet ble tatt på nytt og er byte for byte det samme.
# Gruppens svar 23.10 kl. 09:24 (a): gult i børsometeret en dag uten
# vurdering, i hjelpetekster.py. Bildet ble tatt på nytt og er byte for byte det samme.
# Gruppens svar 23.10 kl. 09:24 (b): aksjesiden for en aksje uten kurser, og
# lenkene dit. Bildet ble tatt på nytt og er byte for byte det samme.
# Gjennomgangen 23.10: gult fra sidens siste børsdag (ECH1) og kommentarene om
# aksjesiden uten kurser i app.py. Bildet ble tatt på nytt og er byte for byte det samme.
# Story 3.4d: fotnoten i aksje.html og demo_startdag i app.py. Bildet er byte
# for byte det samme.
# Flettingen av main inn i grenen for 3.4d (23.10): kildene fra 8.6 og 3.4d
# sammen, saa avtrykket er regnet paa nytt. Bildet ble tatt paa nytt og er byte
# for byte det samme.
# Story 3.4d, VG2: demo_startdag i app.py med ukedag og dato fra tallformat.py.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 3.4d b: fotnoten for «ikke vurdert» i delmalen _fotnote_ikke_vurdert.html,
# med den ekte teksten fra 22.10 kl. 23:19. Bildet ble tatt paa nytt og er byte
# for byte det samme.
# Story 3.4d d: kommentaren om FR-204 i app.py viser til Rettet-linja i prd.md.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av 3.4d 23.10 (BH1, ECH1): aaret i demo_startdag i app.py fra
# idag(). Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen 23.10 (VG6): 3.4d b endret ogsaa aksje.html, som tar inn
# delmalen, og ikke_vurdert for børsometeret i app.py. aksje_uten_kurser.html
# fra 3.4d d er ikke bak bildet.
# Story 3.4e a: demoteksten i fotnoten bare før STARTDAG, i app.py og
# _fotnote_ikke_vurdert.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 3.4e b: setningen om i dag i fotnoten, i app.py og
# _fotnote_ikke_vurdert.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av 3.4e: _fotnoten i app.py med samme i_dag som siden, uten
# setningen om i dag i demoen. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 3.4e a etter svaret 23.10 kl. 19:10: setningen i fotnoten for inneværende
# børsdag, i app.py og _fotnote_ikke_vurdert.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen 23.10 kveld (ECH4): docstringen i _fotnoten i app.py.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.2a a: ankerne ved kursgrafen og KI-teksten, i app.py, aksje.html og
# _perioder.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.2a b: raden uten data i app.py, markedsoversikt.py og
# hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.2a c: stil.css og hjelpetekster.py. Bildet ble tatt paa nytt og er
# byte for byte det samme.
# Story 8.2a d: app.py, markedsoversikt.py og hjelpetekster.py. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Story 8.2a e: app.py og markedsoversikt.py. Bildet ble tatt paa nytt og er
# byte for byte det samme.
# Gjennomgangen av 8.2a 24.10: app.py, markedsoversikt.py og hjelpetekster.py.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 3.5d b: æ, ø og å i meldingene fra demo.py. Bildet ble tatt paa nytt
# og er byte for byte det samme.
# Story 10.2e: KI-tekstene i demoen laget paa nytt med prompten versjon 3, og
# valgt_indeks flyttet fra app.py til hovedindeks.py. Bildet ble tatt paa nytt
# med samme hoeyde og viser den nye teksten for KVST.
# Story 10.2e, rettingen etter gruppens svar 24.10 kl. 21:49: KI-tekstene laget
# paa nytt med prompten versjon 3 rettet. Teksten for KVST ble stoppet, og
# bildet ble tatt paa nytt med hoeyden 1827.
# Story 10.2e, gruppens svar 24.10 kl. 23:23: KI-tekstene laget paa nytt med
# ferdig ordlyd for dagene. KVST ble stoppet igjen, og bildet viser BRFE.
# Story 10.2e, gruppens svar 25.10 kl. 00:51: modellen nevner ikke dagene, og
# setningen om dagene staar under KI-teksten (src/dagene.py). Bildet viser
# fortsatt BRFE, med hoeyden 1934.
# Story 10.2e, gruppens svar 25.10 kl. 12:12 og 12:19: setningen uten «for
# første gang», og «denne dagen» for en dag som ikke er i dag. Bildet viser
# fortsatt BRFE, med hoeyden 1934.
# Story 10.2f, gruppens svar 25.10 kl. 18:34 og 18:35: KI-tekstene laget paa
# nytt med den nye grunnen i prompten. Bildet viser fortsatt BRFE, der teksten
# besto, med hoeyden 1934.
# Story 10.2g, gruppens svar 25.10 kl. 19:54 og 19:56: KI-tekstene laget paa
# nytt med regelen for retningen Ingen, og hver rad har promptens avtrykk
# (demo_ki.py). Bildet viser fortsatt BRFE, der teksten besto, med hoeyden 1894.
# Gjennomgangen av 10.2g (BH1): til_json faar avtrykket fra lag_tekstene.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 10.2h, gruppens svar 25.10 kl. 20:54: KI-tekstene laget paa nytt med
# ordstillingen etter «fordi» og rekkefoelgen paa sjekkene i prompten. Teksten
# for BRFE besto og er den samme, og bildet ble tatt paa nytt og er byte for
# byte det samme, med hoeyden 1894.
# Story 8.6b b: linja «Mål mot børsen» i stil.css og hjelpetekster.py. Bildet
# ble tatt paa nytt og er byte for byte det samme.
# Story 8.6b c: fargetrinnene og rammene i stil.css, og hjelpen i
# hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.6b d: kartet i stil.css og hjelpen i hjelpetekster.py. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Story 8.6b, svaret 26.10 kl. 13:00 (a): rekkefoelgen i kartet og hjelpen i
# hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.6b, svaret 26.10 kl. 13:00 (b): overskriften i feltet i stil.css og
# hjelpen i hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det
# samme.
# Story 8.6b, svarene 26.10 kl. 13:00 (c) og 13:07 (e): tekstnivået i stil.css.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.6b, svaret 26.10 kl. 15:21 (f): tabellen bak «Se tallene som tabell»
# i stil.css og hjelpen i hjelpetekster.py. Bildet ble tatt paa nytt og er byte
# for byte det samme.
# Gjennomgangen av 8.6b 26.10 (ECH4): datoen for børsdagen før i app.py. Bildet
# ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av 8.6b 26.10 (BH, ECH): tekstnivået med @container i stil.css.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.0f: hjelpeskriptet, lenken i _ramme.html og feltet i stil.css.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.0f, b: knappen som flytter feltet. Bildet ble tatt paa nytt og er
# byte for byte det samme.
# Gjennomgangen av 8.0f: grensen 1056 px og rettelsene i hjelp.js. Bildet
# ble tatt paa nytt og er byte for byte det samme.
# Story 2.13: migrasjonen 0008_omsetning.sql. Bildet ble tatt paa nytt og er
# byte for byte det samme.
# Story 8.17a: les_valg for oversikten i perioder.py, og app.py og stil.css.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.17a b): hovedindeks.py, hjelpetekster.py og app.py. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av 8.17a: rettingene i app.py, markedsoversikt.py og
# hovedindeks.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Svaret 30.10 kl. 10:45 (ECH1, VG5): perioder.py, app.py, hovedindeks.py,
# markedsoversikt.py og hjelpetekster.py. Bildet ble tatt paa nytt og er
# byte for byte det samme.
# Gjennomgangen 30.10: rettingene i app.py, hovedindeks.py og
# hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Svaret 30.10 kl. 12:21 (e): hovedindeks.py og hjelpetekster.py. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Gjennomgangen etter svaret kl. 12:21: rettingene i hovedindeks.py. Bildet
# ble tatt paa nytt og er byte for byte det samme.
# Story 8.17b, a: Min liste («Sammenlign med») og datoen i raden, i
# app.py, markedsoversikt.py, perioder.py, hjelpetekster.py, index.html,
# _perioder.html og stil.css. Bildet ble tatt paa nytt og er byte for byte
# det samme.
# Story 8.17b, b: periodevalget i børsometeret, i app.py, boersometer.py,
# hjelpetekster.py, boersometer.html og stil.css. Bildet ble tatt paa nytt og
# er byte for byte det samme.
# Gjennomgangen av 8.17b 03.11: rettingene i app.py, index.html, _perioder.html
# og stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.2b, a: app.py, hjelpetekster.py og stil.css. Bildet ble tatt paa
# nytt og er byte for byte det samme.
# Story 8.2b, b: stripa, kortet Endring, grafen med feltene og navnene,
# periodeknappene og historikken, i app.py, graf.py, ki_visning.py,
# hjelpetekster.py, _ramme.html, aksje.html og stil.css. Bildet ble tatt paa
# nytt med den nye hoeyden.
# Story 8.2b, c: KI-delen etter grafen, bryteren i rammen, innledningen,
# summen, kortet Retning og historikken, i app.py, ki_visning.py, aksje.html
# og stil.css. Bildet ble tatt paa nytt med den nye hoeyden.
# Story 8.2b, d: stil.css. Bildet ble tatt paa nytt og er byte for byte det
# samme.
# Gjennomgangen av 8.2b 04.11: rettingene i app.py, graf.py, ki_visning.py,
# hjelpetekster.py, aksje.html, index.html og stil.css. Bildet ble tatt paa
# nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 09:48: summen med styrken først, i aksje.html.
# Bildet ble tatt paa nytt med samme hoeyde.
# Gruppens svar 04.11 kl. 09:58: lys og mørk søyle, i app.py, hjelpetekster.py
# og stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 09:58: «?» i alle tre sjekkortene, i aksje.html.
# Bildet ble tatt paa nytt med den nye hoeyden.
# Gruppens svar 04.11 kl. 10:01 og 10:04: børsometeret, i hjelpetekster.py og
# stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av 8.2b 04.11: rettingene i hjelp.js og stil.css. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 19:21: styrken i boersometeret, i stil.css. Bildet
# ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 19:21, 2: «?» midt paa periodeknappene, i stil.css.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 20:53 og 20:56, 1: styrken en annen dag, i
# hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 20:53 og 20:56, 2: «ikke vurdert» i boersometeret, i
# hjelpetekster.py og stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av svarene 04.11 kl. 20:53 og 20:56: grunnen paa nivaa 3 og
# hjelpen, i hjelpetekster.py og stil.css. Bildet ble tatt paa nytt og er byte
# for byte det samme; avtrykket er regnet av kildene, ikke av bildet.
# Gruppens svar 05.11 kl. 09:34, 1: fotnoten for en annen grunn, i app.py og
# hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av svar 1 kl. 09:34 (ECH1): fotnoten foelger ruta, i app.py og
# stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 22:23, 1: store ruter i boersometeret, i
# hjelpetekster.py og stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 22:23, 2: lenken under soeylene, i hjelpetekster.py
# og stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 04.11 kl. 22:23, 3: «<navnet> kort fortalt» med «?», i aksje.html
# og hjelpetekster.py. Bildet ble tatt paa nytt med den nye overskriften;
# bunnen av p.dagene er fortsatt 2198 px, maalt i Edge.
# Gruppens svar 04.11 kl. 22:23, 4: ikonene i menyknappene, i _ramme.html og
# stil.css. Bildet ble tatt paa nytt med ikonene; bunnen av p.dagene er fortsatt 2198 px.
# Gjennomgangen av svarene kl. 22:23: hjelpen og etiketten på «?», i
# hjelpetekster.py og aksje.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 05.11 kl. 14:29, 1: merket i stedet for navnet i en stor gul
# rute, i hjelpetekster.py og stil.css. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 05.11 kl. 14:29, 3: «Se dagen i Boersometer», i hjelpetekster.py.
# Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av svarene 05.11 kl. 14:29: kommentaren om grensen i stil.css og
# hjelpen om 1079 px i hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 10.2i: demotekstene med promptversjon 4, i demo_ki_tekster.json. Bildet ble
# tatt paa nytt med den nye teksten for BRFE og er 2225 px hoeyt. Gjennomgangen av
# 10.2i (ECH1): demotekstene laget paa nytt; teksten for BRFE er den samme, og
# bildet ble tatt paa nytt og er byte for byte det samme.
# Story 10.2i, svarene 5.11 kl. 19:13 og 23:36: setningen om samme dag i
# dagene.py, app.py og aksje.html. Bildet ble tatt paa nytt og er 2261 px hoeyt.
# Story 10.2i b: aksjen i dagene.py, hjelpen i hjelpetekster.py og demotekstene.
# Bildet ble tatt paa nytt og er 2235 px hoeyt.
# Story 10.2i c: ordlyden om hovedindeksen i demo_ki.py, hjelpetekster.py og
# demotekstene. Bildet ble tatt paa nytt og er 2261 px hoeyt.
# Story 10.2i d: hjelpen i hjelpetekster.py og demotekstene (HVDO stoppet av
# kontrollen). Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av 10.2i (andre runde): dagene.py, app.py, hjelpetekster.py og
# demotekstene. Bildet ble tatt paa nytt med den nye teksten for BRFE, og er
# fortsatt 2261 px hoeyt.
# Gruppens svar 6.11 kl. 09:55, 1: aksjen mot forrige rad i dagene.py, og hjelpen
# i hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gruppens svar 6.11 kl. 09:55, 2: bransjen bare med minst to aksjer i lista, i
# dagene.py. BRFE er i Energi med tre andre, og bildet ble tatt paa nytt og er byte
# for byte det samme.
# Gjennomgangen av svarene 6.11 kl. 09:55: hjelpetekster.py. Bildet ble tatt paa
# nytt og er byte for byte det samme.
# Gruppens svar 6.11 kl. 11:15, 1: bransjen bare med minst to aksjer med en endring,
# i dagene.py. Ingen aksjedag i demoen faar en annen setning, og bildet ble tatt paa
# nytt og er byte for byte det samme.
# Gruppens svar 6.11 kl. 11:15, 2: ordlyden bare over samme periode, i dagene.py, og
# hjelpen i hjelpetekster.py. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av svarene 6.11 kl. 11:15 (BH2): hjelpetekster.py. Bildet ble tatt
# paa nytt og er byte for byte det samme.
# Story 8.2c: graf.py, den smale grafen. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.2c: app.py, aksje.html, stil.css og hjelpetekster.py, den smale grafen. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av 8.2c: graf.py, app.py og aksje.html. Bildet ble tatt paa nytt og er byte
# for byte det samme.
# Story 10.9: rammen «Signalet forklart», datoen i setningen om dagene, hjelpen og
# demotekstene med promptversjon 5, i aksje.html, stil.css, dagene.py, app.py,
# hjelpetekster.py og demo_ki_tekster.json. Bildet ble tatt paa nytt og er 2345 px
# hoeyt. Tatt med DevTools-protokollen (Page.captureScreenshot) i Edge uten vindu,
# som ga de seks andre bildene byte for byte like.
# Gjennomgangen av 10.9: hjelpetekster.py og demotekstene. Bildet ble tatt paa nytt
# og er byte for byte det samme.
# Story 2.16 og 8.20c: boersdag.py, markedsoversikt.py, perioder.py, graf.py,
# app.py, index.html og hjelpetekster.py. Bildet ble tatt paa nytt og er byte for
# byte det samme.
# Gjennomgangen av 2.16: boersdag.py, markedsoversikt.py og tilstand.py. Bildet ble
# tatt paa nytt og er byte for byte det samme.
# Story 8.20a: aksje.html, _perioder.html, graf.py, ki_visning.py, stil.css og
# hjelpetekstene. Bildet ble tatt paa nytt og er 2300 px hoeyt.
# Gjennomgangen av 8.20a: perioder.py, _perioder.html, boersometer.html, app.py,
# hjelpetekster.py og aksje.html. Bildet ble tatt paa nytt og er byte for byte det samme.
# Story 8.20b: graf.py og aksje.html (BH9, lappen med datoen over tegneflaten),
# stil.css, hjelpetekster.py og app.py. Bildet ble tatt paa nytt og er fortsatt
# 2300 px hoeyt.
# Gjennomgangen av 8.20b: stil.css, hjelpetekster.py og app.py. Bildet ble tatt paa nytt
# og er byte for byte det samme.
# Story 3.4h: boblen nederst i stedet for fotnoten om NewsWeb (aksje.html og
# _investorboble.html), investorsider.py, skriftene og stil.css. Bildet ble tatt paa
# nytt og er 2258 px hoeyt.
# Story 2.11: lista fra basen og «ikke i lista» (app.py, lagring_sqlite.py, oversiktsdata.py,
# markedsoversikt.py, aksjedetalj.py, historikk.py, tilstand.py, hjelpetekster.py og 0009).
# Alle bildene ble tatt paa nytt med DevTools-protokollen og er byte for byte de samme,
# ogsaa etter gjennomgangen.
# Story 2.12: «Dine egne aksjer», «Din egen liste» og merkene «Egen» og «Utenfor målingen»
# (index.html, _egne.html, app.py, valg.py, demo.py, hjelpetekster.py og stil.css). Alle
# bildene ble tatt paa nytt med DevTools-protokollen. Min liste og oversikten ved 390 px er
# nye, fordi delene staar der; de andre er byte for byte de samme. Bildet av «Din egen
# liste» er nytt.
# Story 10.6: «Børsdagen kort fortalt» (index.html, app.py, ki_visning.py, hjelpetekster.py,
# stil.css, dagsgrunnlag.py og demo_ki_dagen.json). Alle bildene ble tatt paa nytt med
# DevTools-protokollen. Bare oversikten ved 390 px er ny (3832 px hoey); de andre er byte for
# byte de samme.
# Flettingen av main (10.6) inn i 2.11: avtrykkene er regnet ut paa nytt. Alle bildene ble
# tatt paa nytt med DevTools-protokollen og er byte for byte de samme.
# Story 8.8: prikkene for signaldagene i kursgrafen (aksje.html, graf.py, app.py og stil.css).
# Alle bildene ble tatt paa nytt med DevTools-protokollen. Aksjesiden er ny og 2258 px hoey;
# de andre er byte for byte de samme.
# Flettingen av main (2.11 og 10.6) inn i 8.8: avtrykkene er regnet ut paa nytt. Alle
# bildene ble tatt paa nytt med DevTools-protokollen og er byte for byte de samme.
# Flettingen av 2.11 (med 10.6) inn i 2.12: avtrykkene er regnet ut paa nytt. Alle bildene
# ble tatt paa nytt med DevTools-protokollen. Bare oversikten ved 390 px er ny (4120 px hoey);
# de andre er byte for byte de samme.
# Main (8.8 og bildet av investorsiden) inn i 2.12, med diffen mot main lik endringene
# 2.12 hadde mot 9594043a: avtrykkene er regnet ut paa nytt, og alle bildene ble tatt paa nytt
# med DevTools-protokollen og er byte for byte de samme.
# Story 8.10: knappen «Innstillinger» i stripa og «Vis hjelp» (_ramme.html, _hjelp.html,
# app.py, innstillinger.py og stil.css). Alle bildene ble tatt paa nytt med DevTools-protokollen,
# og alle viser knappen; hoeydene er de samme.
# Flettingen av 2.12 (med main) inn i 8.10: avtrykkene er regnet ut paa nytt. Aksjesiden, oversikten
# ved 390 px og investorsiden er nye med «Innstillinger» i stripa; de andre er byte for byte de samme.
# Story 8.10b: «Vis KI-tekst» i Innstillinger (app.py og innstillinger.py). Alle bildene ble
# tatt paa nytt med DevTools-protokollen og er byte for byte de samme.
# Flettingen av 8.10 (med 2.12 og main) inn i 8.10b: avtrykkene er regnet ut paa nytt. Alle
# bildene ble tatt paa nytt og er byte for byte de samme.
# Story 8.11: filteret på signalet og de ferdige listene (index.html, _egne.html, app.py og stil.css).
# Alle bildene ble tatt paa nytt med DevTools-protokollen. Oversikten, Min liste og «Din egen
# liste» er nye; de andre er byte for byte de samme.
# Flettingen av 2.12 (med main) inn i 8.11: avtrykkene er regnet ut paa nytt. Alle bildene ble tatt
# paa nytt; bare oversikten ved 390 px er ny (4240 px), de andre er byte for byte de samme.
# Flettingen av 8.10b (med svaret kl. 10:23 og main) inn i 8.11: avtrykkene er regnet ut paa nytt.
# Alle bildene ble tatt paa nytt med DevTools-protokollen, med de samme hoeydene. Aksjesiden, toppen av
# oversikten, boersometeret og investorsiden er som i 8.10b, «Din egen liste» som i 8.11, og
# oversikten og Min liste ved 1280 px og oversikten ved 390 px er nye, med filteret og «Innstillinger».
# Story 8.11b: omsetningsregning.py bak bildene, og «Din egen liste» med de ni ferdige listene i
# demoen (1432 px). Alle bildene ble tatt paa nytt; de andre er byte for byte de samme.
# Gjennomgangen av 8.11b: teksten under «Start fra en ferdig liste» er rettet (BH1, VG4), saa «Din
# egen liste» er tatt paa nytt (fortsatt 1432 px); de andre er byte for byte de samme.
# Flettingen av 8.11 (med 8.10b, svaret kl. 10:23 og main) inn i 8.11b: avtrykkene er regnet ut paa nytt,
# og alle bildene er tatt paa nytt med DevTools-protokollen, med de samme hoeydene. «Din egen liste» er
# som i 8.11b (1432 px), og de andre er som i 8.11.
# Story 8.7: båndet og volumet i kursgrafen (graf.py, aksjedetalj.py, signalberegning.py, aksje.html og
# stil.css). Flettingen av main (med 2.4, 2.6 og 8.14) inn i 8.7: avtrykkene er regnet ut paa nytt, og
# bildene er tatt paa nytt.
# Story 8.21: regnet ut paa nytt med notatene. Bildet slutter ved «Signalet forklart», over
# «Mine notater», og var byte for byte det samme (gjennomgangen, VG6).
# Flettingen av main (2.4, 2.6 og 8.14) inn i 8.21: avtrykkene er regnet ut paa nytt.
# Flettingen av main (8.7 og 8.9) inn i 8.21: avtrykkene er regnet ut paa nytt.
# Story 8.22: de samme filene. Bildet ble tatt paa nytt og er byte for byte det samme.
# Gjennomgangen av 8.22: de samme filene. Bildet er byte for byte det samme.
# Flettingen av main (med 2.4, 2.6, 8.14, 8.7, 8.9 og 2.13b) inn i 8.22: avtrykkene er regnet ut paa nytt,
# og bildene er tatt paa nytt.
# Tillegg 4 til 8.22: stil.css. Bildet er byte for byte det samme.
# Flettingen av main (8.21 og brukertesten 10.11) inn i 8.22: avtrykkene er regnet ut paa nytt, og bildene
# er tatt paa nytt.
# Flettingen av main (8.24) inn i 8.22: avtrykkene er regnet ut paa nytt, og bildene
# er tatt paa nytt.
# Flettingen av main (8.23, del A) inn i 8.22 11.11: avtrykkene er regnet ut paa nytt, og bildene
# er tatt paa nytt.
# Tillegg 3 og 5 til 8.22 (svarene 10.11 kl. 22:44 og 22:55): avtrykkene er regnet ut paa nytt, og
# bildene er tatt paa nytt.
# Flettingen av main (3.6, del C) inn i 8.22 11.11: avtrykkene er regnet ut paa nytt.
# Story 8.25 og flettingen av main (8.22 og 3.6) inn i 8.25: avtrykkene er regnet ut paa nytt.
# Story 8.26, tilleggene 5–20: avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt.
# Flettingen av main (8.26) inn i 3.7 13.11: avtrykkene er regnet ut paa nytt. Bildene ble tatt
# paa nytt og er byte for byte de samme.
# Flettingen av main (3.7) inn i 10.11 13.11: avtrykkene er regnet ut paa nytt, og bildene er tatt
# paa nytt. Bare oversikten ved 390 px er ny (teksten om dagen i demoen).
# Story 8.27 med flettingen av main (8.26, 3.7 og 10.11) 13.11: «Mine notater» i raden øverst og panelet
# (_ramme.html, _notatpanel.html, app.py, hjelp.js, hjelpetekster.py og stil.css), og sju knapper på én rad
# fra 1056 px (gruppens svar 13.11 kl. 10:18). Avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt.
# Story 8.19, spoersmaal 8–10: avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt og er byte for byte de samme.
# Flettingen av main (8.27, 3.7 og 10.11) inn i 8.19 13.11: avtrykkene er regnet ut paa nytt. Bildene ble
# tatt paa nytt og er byte for byte de samme.
# Story 8.29: _egne.html, eodhd_demo.html og stil.css, med flettingen av main (8.27 og 10.11) 13.11.
# Avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt: min-liste-demo.png og notatene-brfe-demo.png
# (investorknappen står over «Mine notater») er nye, de andre byte for byte de samme.
# Tillegg 2 til 8.29 (styrken for én dag som tabellen): _brikker.html, _notat.html, aksje.html og stil.css.
# Avtrykkene er regnet ut paa nytt, og de tre bildene med notatene er nye.
# Flettingen av main (8.19) inn i 8.29 13.11: avtrykkene er regnet ut paa nytt.
# Flettingen av main (8.28) inn i 8.29 13.11: avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt.
# Story 3.3k (tillegg 1): linja nederst og UNDER_ARBEID_TEKST i avtrykket; avtrykket er regnet ut paa nytt.
# Story 2.18 (aksje.html): avtrykket er regnet ut paa nytt, og bildet er tatt paa nytt og er byte for
# byte det samme.
# Story 9.15 (src/dagsgrunnlag.py): avtrykket er regnet ut paa nytt, og bildet er tatt paa nytt og er byte for
# byte det samme.
# Story 9.18: malene, stilen, skriptet og hjelpetekstene er endret (HE2, HE3, HE5, HE8, HE9, HE10,
# HE14, HE16, HE17, HE18). Bildene i docs/appen/ er ikke tatt på nytt i denne storyen (instruksjonen:
# bildene blir i scratchpad), og avtrykkene er regnet ut på nytt. Spørsmål til gruppen i
# spesifikasjonen.
# Story 9.19: bildene er tatt på nytt fra grenen i demoen etter 9.18, så det 9.18 sier om
# bildene over, gjelder ikke lenger. Etter de to trinnene i linja, bruddene i bredden på
# boksen og tabellen på minst 709 px ble alle bildene tatt på nytt igjen, to ganger, og var
# byte for byte de samme.
# Story 9.22: knappen ved et notat med salg heter «Slett notatet, kjøpet og salget» (_notat.html),
# som spørsmålet. Avtrykkene er regnet ut på nytt, og alle de 20 bildene er tatt på nytt i demoen,
# to ganger, byte for byte de samme. notatene-brfe-demo.png, notatene-min-liste-demo.png og
# mobil/notatene-brfe-390-demo.png, som viser knappen, er nye; de andre er byte for byte de samme.
# Avtrykkene er regnet ut fra filene bak bildene slik de står på grenen.
# Story 9.25 (svarene på E1, E2, E4 og E6 i UX-dokumentene): index.html, _egne.html, folg.html,
# ferdig_liste.html, app.py, ki_visning.py og hjelpetekster.py. Avtrykkene er regnet ut på nytt, og
# alle de 20 bildene er tatt på nytt i demoen, to ganger, byte for byte de samme. min-liste-demo.png
# («Min liste» i innledningen) og mobil/oversikten-390-demo.png («Modell: gemma4:e4b, lokal») er nye;
# de andre er byte for byte de samme.
# Gjennomgangen av 9.25 (AA2): teksten i steget for «Notater» (hjelpetekster.py). Avtrykkene er
# regnet ut på nytt, og alle de 20 bildene er tatt på nytt, to ganger, byte for byte de samme.
# Story 9.27 (statusene regner dagen): _egne.html, folg.html, app.py, boersdag.py og markedsoversikt.py.
# Avtrykkene er regnet ut på nytt, og alle de 20 bildene er tatt på nytt i demoen 23.11 og er byte for
# byte de samme, fordi statusen står fast i demoen. Etter svarene 23.11 kl. 22:25 (også aksje.html og
# bekreft_fjern.html) er avtrykkene regnet ut igjen, og de 20 bildene tatt på nytt kl. 22:49–22:52, like.
# Story 9.28 (en egen aksje tatt inn uten kurser): _egne.html, aksje_uten_kurser.html, index.html, app.py,
# valg.py, markedsoversikt.py og hjelpetekster.py. Avtrykkene er regnet ut på nytt, og alle de 20 bildene er
# tatt på nytt i demoen 24.11 kl. 01:01–01:02 og er byte for byte de samme: tilstanden finnes ikke i demoen.
# Story 10.13 (G3 og G4 i kodegjennomgangen av v1): app.py, index.html og stil.css. Avtrykkene er regnet ut på
# nytt, og alle de 20 bildene er tatt på nytt i demoen 30.11, to ganger. Første gang var investorsiden ulik,
# andre gang, kl. 16:50–16:51, var alle byte for byte de samme: demoen har ingen aksje som er tatt ut.
# Story 8.33 («Angre» ved hver aksje som fjernes): _egne.html, app.py og stil.css. Avtrykkene er regnet ut på
# nytt 05.12, også etter kommentaren i _egne.html fra gjennomgangen og teksten FULL_ANGRE i valg.py. Bildene er ikke tatt på nytt: demoen har ingen aksje som fjernes, og HTML-en demoen gir for
# adressene bak bildene, er lik før og etter på alt unntatt versjonen i lenken til stil.css. Den nye regelen
# i stilarket treffer bare skjemaet med «Angre» i kortene, som ikke står i demoen uten et ønske.
# Story 2.27 (bransjen rettes uten ønsker): valg.py. Avtrykkene er regnet ut på nytt 06.12. Bildene er ikke tatt
# på nytt: ingen side, mal eller stil er endret, bare hvilke egne aksjer hentingen retter bransjen for.
# Story 8.34 (aksjene som venter): app.py, markedsoversikt.py, hovedindeks.py, valg.py, stil.css, _egne.html,
# aksje_uten_kurser.html, folg.html og index.html. Avtrykkene er regnet ut på nytt 07.12. Bildene er ikke tatt
# på nytt, etter gruppens svar 07.12 kl. 01:13: de tas til slutt, når omvisningen er godkjent. Til da viser
# bildene av oversikten «7 av 15 aksjer» og «Aksjene 15», mens demoen viser «7 av 14 aksjer», linja «Appen
# følger 15. 1 har ikke tall fredag: 1 mangler kurs.» og «Aksjene» uten tall.
# Etter gruppens svar 07.12 kl. 08:45 (rettingene etter gjennomgangen, også aksje.html): avtrykkene er regnet
# ut på nytt igjen, uten nye bilder: gruppen svarte ja til at bildene viser gamle tall til de tas til slutt.
# Linja i demoen er nå «Tabellen har 15 aksjer. 1 har ikke tall fredag: 1 mangler kurs.»
# Story 8.36 (hoppene lander ved «Aksjene»): index.html, app.py, stil.css og hjelpetekster.py. Avtrykkene er regnet ut på
# nytt 07.12. Bildene er ikke tatt på nytt: i Min liste står «Alle / Min liste» nå rett over tabellen og ikke ved
# overskriften, så bildene av Min liste viser det gamle stedet til bildene tas helt til slutt (gruppens svar
# 07.12 kl. 08:45 på spørsmål 5 i 8.34).
# Story 8.35 (gruppens svar 07.12 kl. 20:55 og 21:00), etter at 8.36 er flettet inn: folg.html, aksje.html, index.html,
# app.py, stil.css og hjelpetekster.py. Avtrykkene er regnet ut på nytt 07.12. Bildene er ikke tatt på nytt: demoen
# har 18 aksjer, og «Følg en aksje» viser søket og lista med «Lista er full», mens bildene viser demoen med 15 til
# de tas helt til slutt (gruppens svar 07.12 kl. 01:13 og 08:45).
# Story 8.35 (gruppens svar 07.12 kl. 23:17, spørsmål 12): aksje.html, app.py og hjelpetekster.py, for setningen om
# demoen i hjelpen ved «Signalet forklart». Avtrykkene er regnet ut på nytt 08.12, og bildene er ikke tatt på nytt.
# Story 8.35 (GT1 i gjennomgangen 08.12): folg.html, der teksten om full liste ikke vises som feil. Avtrykket er
# regnet ut på nytt 08.12, uten nytt bilde.
# Story 8.37a (tenkt kjøp og salg tas bort; gruppens svar 07.12 kl. 22:29 på spørsmål 24): app.py, demo.py,
# etterpaa.py, hjelpetekster.py, lagring_sqlite.py, notater.py, stil.css, _notat.html, _notatpanel.html, aksje.html,
# bekreft_slett_notat.html, folg.html, index.html og innstillinger.html. Avtrykkene er regnet ut på nytt 08.12.
# Bildene er ikke tatt på nytt: bildene av notatene viser dem slik de var før 8.37a, med tenkt kjøp og salg, og
# tas samlet etter 8.37c.
# Story 8.37b (notatkortet, med migreringen 0017; gruppens svar 07.12 kl. 22:29 på spørsmål 24 gjelder også her):
# app.py, demo.py, etterpaa.py, lagring_sqlite.py, notater.py, hjelp.js, stil.css, _notat.html, _notatpanel.html,
# aksje.html, bekreft_slett_notat.html, index.html og 0017_notatlinje.sql. Avtrykkene er regnet ut på nytt 08.12.
# Bildene er ikke tatt på nytt: bildene av notatene viser dem slik de var før 8.37a og 8.37b, uten kortet, og
# tas samlet når 8.37c er bygget.
# Story 8.41 (tilbake-lenken sier hvor man kom fra; gruppens svar 08.12 kl. 16:55 og 17:44): app.py, historikk.py,
# _egne.html, _hovedindeks.html, _investorboble.html, _notat.html, _perioder.html, _ramme.html, aksje.html,
# aksje_uten_kurser.html, bekreft_slett_notat.html, boersometer.html, folg.html, index.html og investorside.html.
# Avtrykkene er regnet ut på nytt 08.12. Bildene er ikke tatt på nytt: bildene av aksjesiden viser lenken øverst
# som «Markedsoversikt» uten vinkel, og tas samlet etter 8.37c (docs/appen/bilder.md).
# Gjennomgangen av 8.41 (M1): kilden til hjelpeteksten «selskap» i hjelpetekster.py. Avtrykkene er
# regnet ut på nytt 08.12, uten nye bilder.
# Rettingene etter gjennomgangen av 8.41: app.py, historikk.py, _perioder.html og en kommentar i stil.css.
# Avtrykkene er regnet ut på nytt 08.12, uten nye bilder.
# Story 8.37c: regnet ut på nytt 08.12 og 09.12, uten nye bilder (se AVTRYKK_BAK_BILDET).
# Story 8.38, PR 2: omvisning.py etter gruppens svar 10.12 kl. 11:40 på spørsmål 46, flettet inn i
# PR 3. Var 7af39df6....
# Story 8.38, PR 3: app.py etter gruppens svar 10.12 kl. 11:40 på spørsmål 45. Var 8a7d94d6....
# Linjene om spørsmål 45 og 46 over er flettet inn i PR 4 10.12. Var 548a3c72... i PR 4.
# Story 8.38, PR 4: valg.py etter gruppens svar 10.12 kl. 11:40 på spørsmål 46. Var eb79ccbd....
# Linjene om spørsmål 45 og 46 over er flettet inn i PR 5 10.12. Var 27688da5... i PR 5.
# Story 8.38, PR 2: omvisning.py etter gruppens svar 10.12 kl. 11:40 på spørsmål 46. Var ca1710b1....
# Story 9.34: src/app.py og src/ki_visning.py (KI-delen når modellen er klar), regnet ut på nytt 09.12
# (gjennomgangen, TH6: i commiten for navnet, ikke i commiten for koden), og app.py igjen 10.12 for
# OSE_KI_TJENESTE=av (BL6). Uten nye bilder: demoen viser ikke den nye linja.
# T1 (gruppens svar 10.12 kl. 11:40): app.py og ki_visning.py, linja for en dag som ikke kan få
# teksten. Var bc326c6d.... Uten nye bilder.
# Story 8.38, PR 1: main med 9.34 og PRD-sjekken flettet inn 10.12 (gruppens svar kl. 15:32), regnet ut
# på nytt. Var 47466811... i PR 1 og c58787ad... på main. Uten nye bilder.
# Story 8.38, PR 2: PR 1 med main flettet inn 10.12, regnet ut på nytt. Var 0757a71f... i PR 2.
# Story 8.38, PR 3: PR 2 med main flettet inn 10.12, regnet ut på nytt. Var 6e098c80... i PR 3.
# Story 8.38, PR 4: PR 3 med main flettet inn 10.12, regnet ut på nytt. Var 54ef9535... i PR 4.
# Story 8.38, PR 5: PR 4 med main flettet inn 10.12, regnet ut på nytt. Var 218f575b... i PR 5.
# Story 8.38, PR 4: valg.py etter gruppens svar 10.12 kl. 15:36. Var e992887b....
# Story 8.38, PR 2: omvisning.py etter gruppens svar 10.12 kl. 15:36. Var e9c90fd8....
# Story 8.38, PR 3: PR 2 med svaret 10.12 kl. 15:36 og main flettet inn 10.12, regnet ut på nytt, uten nye
# bilder. Var 0891763f....
# Story 8.38, PR 4: PR 3 med svaret 10.12 kl. 15:36 og main flettet inn 10.12, regnet ut på nytt, uten nye
# bilder. Var 1f801ae4....
# Story 8.38, PR 5: PR 4 med svaret 10.12 kl. 15:36 og main flettet inn 10.12, regnet ut på nytt, uten nye
# bilder. Var cc7e9bff....
# Story 8.39, kursgrafen: regnet ut på nytt 10.12, uten nye bilder. Var a4afffca....
# Story 8.39, graftittelen: regnet ut på nytt 10.12, uten nye bilder. Var 657cbd87....
# Story 8.39, omvisningen: regnet ut på nytt 10.12, uten nye bilder. Var a4dd3777....
# Story 8.39, demoen: regnet ut på nytt 10.12, uten nye bilder. Var 492a3265....
# Story 8.39, Børsometer: regnet ut på nytt 10.12, uten nye bilder. Var 3ad0362d....
# Story 8.39, hjelpen ved grafen uten setningen om T, B og I: regnet ut på nytt 10.12, uten nye bilder. Var 3b8883ff....
# Story 8.39, B-navnet og den gule streken foran «Grense (Interesse)» (T2 og svaret kl. 11:30): regnet ut på nytt 11.12, uten nye bilder. Var c3c61d33....
# Story 8.39, grunnene med «Vis dagen» på Børsometer (T5): regnet ut på nytt 11.12, uten nye bilder. Var b579d645....
# Story 8.39, konstanten for overskriften uten setning og med_og (ECH9 og BL14): regnet ut på nytt 11.12, uten nye bilder. Var 8b3dbb2e....
# Story 8.39, overskriften på Børsometer bare som setning i steg 22 og hjelpen (T6): regnet ut på nytt 11.12, uten nye bilder. Var b1e88d7c....
# Story 8.39, merkebokstaven og datoen i lappen i 12 px (T7): regnet ut på nytt 11.12, uten nye bilder. Var 40f0e44c....
# Story 8.39, avstandene til navnene fra graf.py (ECH8, BL13, TH19): regnet ut på nytt 11.12, uten nye bilder. Var b00d1a68....
# Story 8.39, krever på radene for T, B, I og den mørke streken i steg 15 (ECH5): regnet ut på nytt 11.12, uten nye bilder. Var 94aa3ce0....
# Story 8.39, tallene i raden for positiv fra tall() (ECH6): regnet ut på nytt 11.12, uten nye bilder. Var e961aa39....
# Story 8.39, en demobase uten justeringsdagen er gammel (ECH4): regnet ut på nytt 11.12, uten nye bilder. Var 97a8686a....
# Story 8.39, kommentaren til OVERSKRIFT i perioder.py (BL12): regnet ut på nytt 11.12, uten nye bilder. Var 1fbadf7e....
# Story 8.39, boksen øverst i steg 15 (spørsmål 20, svaret kl. 13:45): regnet ut på nytt 11.12, uten nye bilder. Var 889ab887....
# Story 8.39, steg 15 delt i to og stegene etter med ett nummer til (spørsmål 21, svaret kl. 14:25): regnet ut på nytt 11.12, uten nye bilder. Var e13d2929....
# Story 8.42, dag for dag og grensen bakover: regnet ut på nytt 10.12, uten nye bilder. Var c3c61d33....
# Story 8.42, datofeltet viser dagen med en gang: regnet ut på nytt 10.12, uten nye bilder. Var 4d8a252a....
# Story 8.42, U144, U142 og egne aksjer: regnet ut på nytt 10.12, uten nye bilder. Var d34b7fab....
# Story 8.42, ordlista: regnet ut på nytt 10.12, uten nye bilder. Var 6f7243fc....
# Story 8.42, rettingene etter hele kodesettet: regnet ut på nytt 10.12, uten nye bilder. Var 07215f67....
# Story 8.42, «børsdagene» i «Mer om grafen» etter svaret 11.12 kl. 11:20: regnet ut på nytt 11.12, uten nye bilder. Var bc0c76d8....
# Story 8.42, steg 18 (steg 17 før 8.39 delte steg 15) med smalere boks og ringen ved «… samlet» (spørsmål 27): regnet ut på nytt 11.12, uten nye bilder. Var ac838c76....
# Story 8.42, Blandet i omvisningen og «Følg en aksje» etter ordlista (spørsmål 25): regnet ut på nytt 11.12, uten nye bilder. Var f7b55377....
# Story 8.42, kortene for sjekkene etter ordlista (spørsmål 26): regnet ut på nytt 11.12, uten nye bilder. Var b32eeeff....
# Story 8.42, main med 8.39 (#214, 12030488) flettet inn 11.12: regnet ut på nytt, uten nye bilder. Var 208ae489... på main og 2fc8c28a... på grenen.
# Story 8.42, tillegg A og B: merkene og ikonene i boksene, og kildelinja: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var 486967b8....
# Story 8.42, tillegg C: datoen i graftittelen og «Kurs (justert)»: regnet ut på nytt 11.12, uten nye bilder. Var 823b8995....
# Story 8.42, tillegg F: «Til ‹måned›» på linja med pilene: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var 5d7cde41....
# Story 8.42, tillegg D: «Mer om grafen» i rader: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var 3ca6f550....
# Story 8.42, rettingene etter testene for tilleggene: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var ade412bb....
# Story 8.42 (spørsmål 31, gruppens svar 11.12 kl. 20:20): linja over KI-teksten og «Om sjekkene». Var bc4e992d....
# Story 8.42 (spørsmål 33, gruppens svar 11.12 kl. 20:20): «børsdagene» i raden for trenden. Var 5c4f00d2....
# Story 8.42 (spørsmål 35, gruppens svar 11.12 kl. 20:20): «justert for utbytte og splitt» i etiketten til grafen. Var ed3593d0....
# Story 8.42 (regel 13): «Signalet er lagret fra» står også når ingen dag i grafen har signal. Var c0520a24....
# Story 8.42 (CI): variablene i den ene :root-regelen og velgerne for «Mer om grafen» skrevet ut. Var 59274302....
# Story 8.42, gjennomgangen 11.12, L1 (linja om grensen bakover én gang): regnet ut på nytt 12.12, uten nye bilder. Var 6533b5e5....
# Story 8.42, gjennomgangen 11.12, L3 («ganger» i raden for Interesse): regnet ut på nytt 12.12, uten nye bilder. Var 05d6174c....
# Story 8.42, gjennomgangen 11.12, L4 (hjelpen «Kurs (justert)» nevner splitten): regnet ut på nytt 12.12, uten nye bilder. Var d27e5035....
# Story 8.42, gjennomgangen 11.12, L5 («snittet de siste … børsdagene» i omvisningen): regnet ut på nytt 12.12, uten nye bilder. Var cfc89b97....
# Story 8.42, gjennomgangen 11.12, L6 (forklaringen over kalenderen som rader): regnet ut på nytt 12.12, uten nye bilder. Var 7b0c9241....
# Story 8.42, gjennomgangen 11.12, L9 (Børsometer regner første dag med signal som oversikten): regnet ut på nytt 12.12, uten nye bilder. Var 9f7a8259....
# Story 8.42, gjennomgangen 11.12, L7 (raden for hver tekst etter «–» over kalenderen): regnet ut på nytt 12.12, uten nye bilder. Var b3af5166....
# Story 8.42, gjennomgangen 11.12, L8 (brikkene T, B og I i kortene for sjekkene): regnet ut på nytt 12.12, uten nye bilder. Var 4da3a0e8....
# Story 8.42, gjennomgangen 11.12, T1 og L2 (terskelen over radene, og bare retningene grafen har): regnet ut på nytt 12.12, uten nye bilder. Var 92ac75ac....
# Story 8.42, gjennomgangen 11.12, T2 (kravene fra FR-202 i «Mer om grafen»): regnet ut på nytt 12.12, uten nye bilder. Var 0a5f1fd3....
# Story 8.42, gjennomgangen 11.12, T1 (eget navn på retningene i grafen): regnet ut på nytt 12.12, uten nye bilder. Var f5ed0aa0....
# Story 8.42, gjennomgangen 11.12, T4 (én dato for når signalet begynner): regnet ut på nytt 12.12, uten nye bilder. Var 42b172d3....
# Story 8.42, gjennomgangen 11.12, T5 (ordlista og vakten: «vanlig» for «median», «ga +1» for «pekte opp»): regnet ut på nytt 12.12, uten nye bilder. Var 54fc1d3b....
# Story 8.43, filteret i tre nivåer (AK1–AK5): regnet ut på nytt 12.12, uten nye bilder. Var 6fb8c452....
# Story 8.43, linja under «Målt omsetning» og hjelpen om nivåene (AK8, AK9): regnet ut på nytt 12.12, uten nye bilder. Var b330d8f1....
# Story 8.43, Vikvåg Forbruk med 4,0 MNOK i demoen (AK11): regnet ut på nytt 12.12, uten nye bilder. Var c9d90986....
# Story 8.43, gjennomgangen 12.12, L3 (OMSETNINGSFILTER er tatt bort): regnet ut på nytt 12.12, uten nye bilder. Var 8c540116....
# Story 8.43, gjennomgangen 12.12, L1 (hel_mnok i linja og hjelpen): regnet ut på nytt 12.12, uten nye bilder. Var bbca30bf....
# Story 8.43, gjennomgangen 12.12, L2 (den nedre grensen mellom 0 og 32): regnet ut på nytt 12.12, uten nye bilder. Var 82f57659....
# Story 8.43, gjennomgangen 12.12, BL11 (32 MNOK i hjelpen om nivåene): regnet ut på nytt 12.12, uten nye bilder. Var 08033928....
# Story 8.43, gjennomgangen 12.12, L10 (kommentaren over DEMOBOERSEN): regnet ut på nytt 12.12, uten nye bilder. Var 5089f340....
# Story 8.48, rekkefølgen i to deler og tekstene uten «trykk» (omvisning.py): regnet ut på nytt 14.12, uten nye bilder. Var dfb63fbe....
# Story 8.48, delene, valgsteget, knappene, valget under «Omvisning», laget over siden og de tre gangene (hjelp.js og stil.css): regnet ut på nytt 14.12, uten nye bilder. Var 1aa66c9c....
# Story 8.48, selvåpningen slutter bare etter «Utforsk selv» eller «Fortsett til del 2» (svaret 14.12 kl. 01:08): regnet ut på nytt 14.12, uten nye bilder. Var 0a49593b....
# Story 8.48, gjennomgangen 14.12, M2 (b): lyttere i fangstfasen i stedet for laget over siden (hjelp.js og stil.css): regnet ut på nytt 14.12, uten nye bilder. Var 5d20d358....
# Story 8.48, gjennomgangen 14.12, L1: fokus til knappene etter Tab og Shift+Tab (hjelp.js): regnet ut på nytt 14.12, uten nye bilder. Var 740cbb4a....
# Story 8.48, gjennomgangen 14.12, L4: aria-modal false i steg 3 (hjelp.js): regnet ut på nytt 14.12, uten nye bilder. Var c407a7ef....
# Story 8.48, gjennomgangen 14.12, L6: «‹ Min liste» i steg 22 (omvisning.py): regnet ut på nytt 14.12, uten nye bilder. Var 1af7f31e....
# Story 8.48, gruppens svar 14.12 kl. 10:50, spørsmål 11: avslutt til høyre (stil.css): regnet ut på nytt 14.12, uten nye bilder. Var a5567ff9...
# Story 8.48, gruppens svar 14.12 kl. 10:50, spørsmål 10: nøklene for hver versjon fra 8.44 (hjelp.js, app.py og _ramme.html): regnet ut på nytt 14.12, uten nye bilder. Var cf170bef...
# Omvisningen, steg 1 og 2 (gruppens svar 14.12 kl. 12:50, omvisning.py): regnet ut på nytt 14.12, uten nye bilder. Var e9850ae1...
# Story 8.46, den nyeste lista over Oslo Børs (hjelpetekster.py): regnet ut på nytt 13.12, uten nye bilder. Var dfb63fbe....
# Story 8.46, lista hentes når den mangler (valg.py): regnet ut på nytt 13.12, uten nye bilder. Var 4090d0ad....
# Story 8.46, teksten når lista over Oslo Børs er tom (app.py, folg.html og _egne.html): regnet ut på nytt 13.12, uten nye bilder. Var 5696bddc....
# Story 8.46, treff fra starten først i søket (ferdige_lister.py, app.py og hjelp.js): regnet ut på nytt 13.12, uten nye bilder. Var 4f4dad42....
# Gjennomgangen av 8.46, T10 (datoen for lista over Oslo Børs bare i den ekte versjonen, hjelpetekster.py og app.py): regnet ut på nytt 14.12, uten nye bilder. Var 26984990....
# Fletting av main med 8.51 og 8.48 inn i 8.46 (hjelpetekster.py, valg.py, app.py, folg.html, _egne.html, ferdige_lister.py og hjelp.js fra 8.46): regnet ut på nytt 14.12, uten nye bilder. Var e9850ae1....
# Gjennomgangen av 8.46, T5: hjelpen følger tabellen uten en lagret liste (hjelpetekster.py, boerslista.py og app.py): regnet ut på nytt 14.12, uten nye bilder. Var bd1bd0a9....
# Story 8.46, boerslista.py er med bak sidene, fordi app.py importerer den (test_avtrykket_dekker_modulene_appen_og_demoen_importerer): regnet ut på nytt 14.12, uten nye bilder. Var 6714c363....
# Fletting av main med #222 inn i 8.46 (omvisning.py fra #222, boerslista.py, hjelpetekster.py og app.py fra 8.46): regnet ut på nytt 14.12, uten nye bilder. Var 247ed036....
# Fletting av main med #224 (U140, stil.css og hjelp.js) inn i 8.46: regnet ut på nytt 14.12, uten nye bilder. Var 663423d3...
# «Din egen liste» i begge versjonene (gruppens svar 14.12 kl. 15:10, _egne.html og stil.css): regnet ut på nytt 14.12, uten nye bilder; bildene tas i bilderunden (svaret kl. 15:05). Var 67432378...
# Fletting av main med 8.46 (e051fc10) inn i 8.47 (app.py fra 8.46 og 8.47): regnet ut på nytt 14.12, uten nye bilder. Var 67432378....
# Story 8.52, knappene i månedsvalget med fast bredde (gruppens svar 15.12 kl. 08:52 og 08:55, stil.css): regnet ut på nytt 15.12, uten nye bilder. Var 1aa0d54e....
# Story 4.4, reserveteksten og promptversjon 8 og dag-4 (gruppens svar 18.12 kl. 22:45 og 22:47; filene i src/ som storyen endrer): regnet ut på nytt 18.12, uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 0c1bc1ee....
# Gruppens prøve av 4.4, merkelappene i promptene (gruppens svar 19.12 kl. 16:45 og 16:50 (2); ki_prompt.py, ki_dagen.py og demo_ki.py): regnet ut på nytt 19.12, uten nye bilder, fordi demoen viser tekstene som er laget med versjon 7 og dag-3, og de står. Var 95ea8f52....
# Story 4.4, dag-5 og setningen om reserveteksten i hjelpen (gruppens svar 20.12 kl. 18:55, a, c og d; ki_dagen.py, demo_ki.py, hjelpetekster.py, app.py og malene): regnet ut på nytt 20.12, uten nye bilder, fordi demoen viser dagteksten fra dag-3 og setningen bare står i den ekte versjonen. Var 4eebd3b8....
# Story 2.29, AHTS i BRANSJE (ferdige_lister.py, gruppens svar 19.12 kl. 20:00): regnet ut på nytt 19.12 på main, uten nye bilder. Var 0c1bc1ee....
# Fletting av main med 2.29 (d11a955f) inn i 4.4 (ferdige_lister.py fra 2.29, og filene 4.4 endrer): regnet ut på nytt 20.12, uten nye bilder. Var 1558a582... på 4.4 og 9e221fe8... på main.
# Story 8.53, «De 18 mest omsatte» og linja om Min liste, med rettingene etter gjennomgangen (gruppens svar 20.12 kl. 21:20, 21:23, 23:34 og 23:40; ferdige_lister.py, valg.py, dagsgrunnlag.py, ki_oppsett.py, app.py, hjelpetekster.py, _ki_oppsett.html og ferdig_liste.html): regnet ut på nytt 20.12 etter rettingene, uten nye bilder; bildene tas i neste bilderunde (issues.md). Var 88a4cf23....
# Story 8.54, de små rettingene etter 4.4 (gruppens svar 20.12 kl. 21:57, d, e, f, g og h; tallformat.py, ki_oppsett.py, ferdige_lister.py, app.py, index.html, ferdig_liste.html og stil.css): regnet ut på nytt 21.12 etter g og h, uten nye bilder; bildene tas i neste bilderunde (issues.md). Var dfe6b35f....
# Story 8.54, rettingene etter gjennomgangen og svaret om innledningen (gruppens svar 21.12 kl. 17:31 og 17:51; app.py, ki_dagen.py, ki_oppsett.py, ferdig_liste.html og stil.css): regnet ut på nytt 21.12 til slutt, etter alle rettingene (AK1), uten nye bilder; bildene tas i neste bilderunde (issues.md). Var d986c287....
# Rettet 2026-12-22 (story 2.28, gruppens svar kl. 20:21): avtrykkene er regnet
# på nytt fordi src/lagring_sqlite.py er endret (bildet av forrige børsdag fra
# starten av kjøringen, unntaket fra AD-7). Bildene er ikke tatt på nytt, fordi
# endringen ikke endrer noe demosidene viser. Med main-versjonen av fila
# (46b65544) ga hvert avtrykk det som sto her før.
# Rettet 2026-12-23 (story 2.28, gruppens svar kl. 13:20 og 13:35: ECH1, ECH2, BL1–BL3): regnet på
# nytt fordi src/fetch_prices.py, src/lagring_sqlite.py og src/ki_tekst.py er endret. Bildene er ikke
# tatt på nytt, fordi endringene bare gjelder hentingen og utskriften, ikke noe demosidene viser.
# Var d33303ac....
# Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var 7027375e... på 46b65544 og d8a1da95... før BL1.
# Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 6c1d0db9... på c8f47ec5.
# Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 17b55a3a... på 2df332d6.
# Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var f4c287b2....
# Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var a0045690....
# Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 62ea4820....
# Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var c885ae3c....
# Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var 8b23f233... på a7cc1ca7.
# Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 6929facd....
# Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 34845532....
# Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi aksje.html, stil.css, historikk.py og hjelpetekster.py er endret. Uten nytt bilde, fordi bildet slutter over «Signalet dag for dag». Var a0062a7d....
AVTRYKK_BAK_AKSJESIDEN = "1066f5d0ce16930ffd25105521493e402e3ef5db9357dc14fdbac2c1b7c94096"
SLIK_TAS_AKSJESIDEN = (
    "Aksjesiden er endret, så bildet av den viser noe annet enn demoen. Ta "
    f"{AKSJESIDEBILDET} på nytt med fremgangsmåten i spesifikasjonen 3.3b, mot /aksje/BRFE: "
    "demobasen i en midlertidig mappe (lagring_sqlite.BASE_STI dit), OSE_DEMO=1, "
    "waitress på en ledig port, og msedge --headless --disable-gpu --hide-scrollbars "
    f"--window-size=1280,{HOEYDE_PAA_AKSJESIDEN} med egen --user-data-dir. Bildet skal slutte "
    "ved bunnen av rammen «Signalet forklart» (section.ki) etter grafen, med setningene om dagene "
    "og om samme dag og KI-teksten: mål den og endre "
    "HOEYDE_PAA_AKSJESIDEN hvis den har flyttet seg. Oppdater så "
    "AVTRYKK_BAK_AKSJESIDEN til {avtrykk} i samme commit."
)


# Gruppens svar 05.11 kl. 12:14 og 12:20: toppen av oversikten står synlig
# under beskrivelsen, og bak knappen står også hele bilder av børsometeret og
# Min liste ved 1280 px og av oversikten og børsometeret ved 390 px. Bare
# demoen. Hvert bilde har adressen, bredden og høyden det er tatt med, filene
# bak det og sitt avtrykk. Bildene ved 390 px er tatt i en iframe som er 390 px
# bred, fordi Edge uten vindu ikke ble 390 px bredt (bildet ble kuttet til
# høyre, 05.11). Høydene er målt i Edge til bunnen av siden, og toppen slutter
# over periodeknappene, som står 632 px ned.
FILENE_BAK_BOERSOMETERET = (*FILENE_BAK_AKSJESIDEN, "src/boersometer.py", "src/templates/boersometer.html")
FILENE_BAK_MIN_LISTE = (*FILENE_BAK_AKSJESIDEN, "src/templates/index.html")
# Story 8.21: Innstillinger med bryteren «Notater».
FILENE_BAK_INNSTILLINGER = (*FILENE_BAK_AKSJESIDEN, "src/templates/innstillinger.html")
# Gruppens ønske 08.11 kl. 23:59 (story 3.4h): investorsiden for BRFE i demoen,
# med tegningen og boblen. demo.py gir navnene (DEMOUNIVERS).
FILENE_BAK_INVESTORSIDEN = (
    "src/app.py",
    "src/demo.py",
    "src/investorsider.py",
    "src/templates/investorside.html",
    "src/static/investorsider/brfe.svg",
    "src/static/investorsider/bobler.json",
)
# Story 8.22 (gjennomgangen, VG2, og tillegget 10.11 kl. 17:16): «Følg en aksje»
# med Kraft valgt i demoen, med filteret og lista. Tillegg 3: sorteringen og
# tabellen i stedet for forslagene.
FILENE_BAK_FOLG = (*FILENE_BAK_AKSJESIDEN, "src/templates/folg.html", "src/static/hjelp.js")
# Story 9.21 (gruppens svar 17.11 kl. 22:18): spørsmålet før et notat slettes (HE2 i 9.18),
# siden «Slett» ved notatet på aksjesiden går til.
FILENE_BAK_SLETT_NOTAT = (*FILENE_BAK_AKSJESIDEN, "src/templates/bekreft_slett_notat.html")
TOPPEN_AV_OVERSIKTEN = "docs/appen/oversikten-topp-demo.png"
DE_NYE_BILDENE = {
    # Story 8.32: 615 -> 690, med linja «Halvfet og strek» i «Slik leser du tabellen»,
    # så hele kortet er med, over periodeknappene som før.
    TOPPEN_AV_OVERSIKTEN: ("/", 1280, 690, MALENE_BAK_BILDET),
    # Gruppens ønske 09.11 kl. 22:01 (tillegg 5 til ekstravinduet): investorsiden
    # står rett under aksjesiden i knappen, fordi man kommer dit fra aksjesiden.
    # Rekkefølgen her er rekkefølgen i knappen.
    # Story 8.26 (tilleggene 5–20): 948 -> 986, med linja «Oppdatert …» (tillegg 17).
    "docs/appen/investorsiden-brfe-demo.png": ("/investorside/BRFE", 1280, 986, FILENE_BAK_INVESTORSIDEN),
    # Story 8.20b: 1682, med kortene «Mål mot børsen» og «Slik leser du
    # børsometeret» øverst og to linjer i bransjeoverskriftene. Var 1329.
    # Story 8.23 (tillegg 3): 3136, med tabellen åpen fra start. Var 1682.
    # Story 8.26: 3136 -> 3095 (knappene i raden øverst, uten raden under demolinja).
    # Story 8.32: 3095 -> 3114, med setningen om tabellen i «Rammen» (en linje til).
    # Story 8.60: 3114 -> 3524, tatt på nytt i demoen med 18 aksjer (8.35), målt i Edge 29.12.
    "docs/appen/boersometeret-demo.png": ("/boersometer", 1280, 3524, FILENE_BAK_BOERSOMETERET),
    "docs/appen/min-liste-demo.png": ("/min-liste", 1280, 1155, FILENE_BAK_MIN_LISTE),
    # Story 8.20a: 3509, med datoen og pilene på egen linje ved 390 px. Var 3524.
    # Story 2.12: 3797, med «Dine egne aksjer» under tabellen.
    # Story 8.11: 3917, med filteret på signalet og forbeholdet over tabellen.
    # Story 10.6: 3832, med «Børsdagen kort fortalt» under tabellen.
    # Flettingen av 2.11 (med 10.6) inn i 2.12: 4120, med «Dine egne aksjer» og så
    # «Børsdagen kort fortalt» under tabellen (utdraget 08.11 §1).
    # Flettingen av 2.12 inn i 8.11: 4240, med filteret, «Dine egne aksjer» og «Børsdagen kort fortalt».
    # Story 8.23: 4444, med meldingen øverst, antallet i filteret, «Dine egne aksjer» som tabell
    # og «Vis meg rundt» fra 8.9. Var 4240.
    # Story 10.10: 4602, med navnene og bransjene i «Børsdagen kort fortalt». Var 4444.
    # Story 10.10, tillegget kl. 17:21: 4810, med Gemma-teksten og de tre nye delene.
    # Story 8.26: 4534, med knappene i raden øverst, uten fotnoten og filteret (målt etter flettingen av 10.10).
    # Story 8.26 (tilleggene 5–20): 4534 -> 4424, uten eksempelboksen (tillegg 19).
    # Story 8.27: 4424 -> 4477, med «Mine notater» i raden øverst (en linje til ved 390 px).
    # Story 9.19: 4477 -> 4773, hele siden, med styrken og retningen under navnet i hver rad
    # (HE3 i 9.18), målt i Edge 17.11.
    # Story 8.32: 4773 -> 4867, med linja «Halvfet og strek» i «Slik leser du tabellen».
    # Story 8.34: siden er 4898 px høy med linja «Appen følger 15. 1 har ikke tall fredag: 1 mangler kurs.»,
    # målt 06.12. Bildet er ikke tatt på nytt (gruppens svar 07.12 kl. 01:13), så høyden står.
    "docs/appen/mobil/oversikten-390-demo.png": ("/", 390, 4867, MALENE_BAK_BILDET),
    # Story 8.20b: 3327, med kortene under hverandre og feltene bredt nok til
    # linja med antallet og snittet, så kartet er høyere. Var 1687.
    # Story 8.23 (tillegg 3): 5021, med tabellen åpen fra start. Var 3327.
    # Story 8.26: 5021 -> 5083 (knappene i raden øverst, på flere linjer ved 390 px).
    # Story 8.26 (tilleggene 5–20): 5083 -> 5103, med «Uten ramme» i forklaringen (tillegg 7).
    # Story 8.32: 5103 -> 5142, med setningen om tabellen i «Rammen» (to linjer til ved 390 px).
    # Story 8.60: 5142 -> 5591, tatt på nytt i demoen med 18 aksjer (8.35), målt i Edge 29.12.
    "docs/appen/mobil/boersometeret-390-demo.png": ("/boersometer", 390, 5591, FILENE_BAK_BOERSOMETERET),
    # Gruppens ønske 09.11 kl. 22:01: investorsiden for BRFE ved 390 px, sist
    # blant bildene ved 390 px, hele siden (1117 px).
    # Story 8.26 (tilleggene 5–20): 1117 -> 1155, med linja «Oppdatert …» (tillegg 17).
    # Story 8.27: 1155 -> 1207, med «Mine notater» i raden øverst (en linje til ved 390 px).
    "docs/appen/mobil/investorsiden-brfe-390-demo.png": ("/investorside/BRFE", 390, 1207, FILENE_BAK_INVESTORSIDEN),
    # Tillegg 5 til 8.22 (svaret 10.11 kl. 22:55): «Følg en aksje» med Kraft valgt ved 390 px, hele
    # siden, og «Mine notater» på aksjesiden for BRFE ved 390 px, bare delen (id-en mine-notater),
    # klippet ut med 16 px over og under, fordi hele aksjesiden er for høy. Etter de andre ved 390 px.
    # Story 8.26: 1573 -> 1636 (knappene i raden øverst, på flere linjer ved 390 px).
    # Story 8.26 (tilleggene 5–20): 1636 -> 1722, med «Oppdatert …» og antallet på brikkene (tillegg 17).
    "docs/appen/mobil/folg-en-aksje-390-demo.png": ("/folg?bransje=Kraft", 390, 1722, FILENE_BAK_FOLG),
    # Tillegg 2 til 8.29: 1354 -> 1353, styrken 1 og 0 av 3 som tekst uten pille i notatene.
    "docs/appen/mobil/notatene-brfe-390-demo.png": ("/aksje/BRFE", 390, 1353, FILENE_BAK_AKSJESIDEN),
    # Story 2.12: «Din egen liste» i Min liste, bare delen (id-en
    # din-egen-liste), klippet ut med 16 px over og under.
    # Story 8.11: 1216, med «Start fra en ferdig liste» nederst.
    # Gruppens ønske 08.11 kl. 23:59: investorsiden for BRFE, 948 px, hele siden.
    # Flettingen av 2.12 inn i 8.11: 1216 som i 8.11, med «Start fra en ferdig liste».
    # Story 8.11b: 1432, med de ni ferdige listene i demoen.
    # Story 8.22: 1628, med de tre stegkortene og 11 ferdige lister i demoen.
    # Tillegg 4 (svaret 10.11 kl. 22:50): 1634, med statusen og «Slik bytter du nøkkel» i steg 2.
    # Gjennomgangen av tillegg 4: 1714, med teksten for Docker i «Slik bytter du nøkkel».
    # Tillegg 3 (svarene 10.11 kl. 22:44): 1454, med én knapp per bransje i stedet for lister. Var 1714.
    # Story 8.26: 1454 -> 1474 (tabellen «Dine egne aksjer» med navnet og bransjen på to linjer).
    # Story 8.26 (tillegg 12): 1474 -> 1389, stegkortene som på tavla, med kallene bak «?».
    # Story 8.26 (tilleggene 5–20): 1389 -> 1709, «Følg flere aksjer» med kortene per bransje (tillegg 14 og 15).
    # Story 8.28: 1709 -> 1763, knappen «De 15 mest omsatte» først i steg 3.
    # Story 8.29 (svarene 13.11, tillegg 1): 1709 -> 1339, én overskrift, delen uten ramme og bransjekortene
    # stablet i kolonner.
    # Flettingen av 8.28 inn i 8.29: 1339, fordi brikken «De 15 mest omsatte» står på samme rad i steg 3.
    "docs/appen/din-egen-liste-demo.png": ("/min-liste", 1280, 1339, FILENE_BAK_MIN_LISTE),
    # Story 8.22: «Følg en aksje» i demoen med Kraft valgt, hele siden (1326 px), sist i knappen.
    # Flettingen av main (8.9, «Vis meg rundt») inn i 8.22: 1368. Bekreftelsen sier «Demo Børs» i
    # demoen (folg.html); bildet er byte for byte det samme.
    # Tillegg 3: 1252, med sorteringen og tabellen i stedet for forslagskortet. Var 1368.
    # Story 8.26: 1252 -> 1211 (knappene i raden øverst, uten raden under demolinja).
    # Story 8.26 (tilleggene 5–20): 1211 -> 1251, med «Oppdatert …» og antallet på brikkene (tillegg 17).
    "docs/appen/folg-en-aksje-demo.png": ("/folg?bransje=Kraft", 1280, 1251, FILENE_BAK_FOLG),
    # Story 8.21 (tillegg 2, gruppens svar 10.11 kl. 15:57): «Mine notater» på
    # aksjesiden for BRFE og samlet i Min liste, bare delen (id-en
    # mine-notater), klippet ut med 16 px over og under, og Innstillinger med
    # bryteren «Notater», hele siden.
    "docs/appen/notatene-brfe-demo.png": ("/aksje/BRFE", 1280, 942, FILENE_BAK_AKSJESIDEN),
    # Story 8.24: 1346, med knappene ved hvert notat i Min liste. Var 1182.
    "docs/appen/notatene-min-liste-demo.png": ("/min-liste", 1280, 1346, FILENE_BAK_MIN_LISTE),
    # Flettingen av main (8.9) inn i 8.21: 1062, med «Vis meg rundt» øverst. Var 1021.
    # Story 8.24: 1060, uten «?» ved Notater. Var 1062.
    # Story 8.26: 1060 -> 1019 (knappene i raden øverst, uten raden under demolinja).
    # Story 8.26 (tilleggene 5–20): 1019 -> 1057, med linja «Oppdatert …» (tillegg 17).
    "docs/appen/innstillinger-demo.png": ("/innstillinger", 1280, 1057, FILENE_BAK_INNSTILLINGER),
    # Story 3.3k (svaret 12.11 kl. 17:09, spørsmål 4): panelet «Mine notater» åpent på
    # oversikten, de første 1000 px, og første steg i «Vis meg rundt» på oversikten,
    # 1000 px slik vinduet står når steget vises (siden ruller til steget).
    "docs/appen/notatpanelet-demo.png": ("/", 1280, 1000, FILENE_BAK_MIN_LISTE),
    # Gjennomgangen (ECH1): omvisningen bygges i app.py (demo=), så app.py er med.
    "docs/appen/vis-meg-rundt-demo.png": ("/", 1280, 1000, FILENE_BAK_MIN_LISTE),
    # Story 9.21 (gruppens svar 17.11 kl. 22:18): «Signalet dag for dag» på aksjesiden for BRFE
    # med september valgt, bare delen (id-en signalet-dag-for-dag), klippet ut med 16 px over
    # og under, så lenken «Til oktober 2026» synes (HE14 i 9.18). Og spørsmålet før et notat
    # slettes (HE2), siden knappen «Slett notatet, kjøpet og salget» (9.22) ved notatet om BRFE
    # fra 22.09 går til, 640 px, hele siden. Målt i Edge 18.11. Hvordan de tas på nytt,
    # står i SLIK_NAAS_BILDET.
    # Rettet 2026-12-30 (story 8.61): 977 -> 1096, med kortene over kalenderen. Målt i Edge 30.12.
    "docs/appen/signalet-dag-for-dag-demo.png": ("/aksje/BRFE?maaned=2026-09", 1280, 1096, FILENE_BAK_AKSJESIDEN),
    "docs/appen/slett-notatet-demo.png": ("/aksje/BRFE", 1280, 640, FILENE_BAK_SLETT_NOTAT),
}
# Story 3.3k (svaret 12.11 kl. 17:09): bildene i knappen «Bilder av appen (demoen)» i
# rekkefølgen fra knapperaden øverst, med sidene man kommer til rett etter: Markedsoversikt
# (oversikten, aksjesiden, notatene på aksjesiden, investorsiden), Børsometer, Min liste
# (Min liste, «Din egen liste: kom i gang», «Følg en aksje», notatene i Min liste), Mine
# notater, Innstillinger og «Vis meg rundt». Toppen av oversikten står over knappen.
# Story 9.21 (gruppens svar 17.11 kl. 22:18): «Signalet dag for dag» står rett etter
# aksjesiden, og spørsmålet før et notat slettes rett etter notatene på aksjesiden.
BILDENE_I_KNAPPEN = (
    SKJERMBILDET,
    AKSJESIDEBILDET,
    # Story 9.21 (gruppens svar 17.11 kl. 22:18): lenken tilbake i «Signalet dag for dag»
    # rett etter aksjesiden, og spørsmålet før et notat slettes rett etter notatene.
    "docs/appen/signalet-dag-for-dag-demo.png",
    "docs/appen/notatene-brfe-demo.png",
    "docs/appen/slett-notatet-demo.png",
    "docs/appen/investorsiden-brfe-demo.png",
    "docs/appen/boersometeret-demo.png",
    "docs/appen/min-liste-demo.png",
    "docs/appen/din-egen-liste-demo.png",
    "docs/appen/folg-en-aksje-demo.png",
    "docs/appen/notatene-min-liste-demo.png",
    "docs/appen/notatpanelet-demo.png",
    "docs/appen/innstillinger-demo.png",
    "docs/appen/vis-meg-rundt-demo.png",
)
# Story 3.3k: bildene ved 390 px i docs/appen/mobil/, i en egen knapp etter den første, i
# samme rekkefølge, med setningen om mobil først (spørsmål 2 og 3).
MOBILMAPPA = "docs/appen/mobil/"
# Bilderunden 14.12 (gruppens svar kl. 15:00 og 19:59): bildene av den ekte versjonen,
# uten tall fra EODHD (regel 16), tatt av gruppen, i rekkefølgen på bildesiden.
EKTEMAPPA = "docs/appen/ekte/"
BILDENE_AV_DEN_EKTE = tuple(
    EKTEMAPPA + navn
    for navn in (
        "innstillinger.png",
        "din-egen-liste-topp.png",
        # Gruppens bilder kl. 23:29 på 196b3b08, etter #232 (rettelsen 15.12 kl. 00:27).
        "din-egen-liste.png",
        "dine-egne-aksjer.png",
        "folg-en-aksje.png",
        "mine-notater-topp.png",
        "notater.png",
        "hjelp.png",
    )
)
MOBILKNAPPEN = "Bilder av appen på mobil (demoen)"
# Story 9.19 (gruppens svar 17.11 kl. 18:26): knappen med bildene ved 390 px er tatt
# bort, og én linje rett etter knappen med bildene lenker til mappa, med gruppens ord
# «mobil kanskje kommer senere». Bildene står i mappa og i «Mappestruktur».
MOBILLINJEN = (
    "Bildene fra smal skjerm, 390 px bred som på en mobil, ligger i "
    f"[`{MOBILMAPPA}`]({MOBILMAPPA}). I v1 svarer appen bare på denne maskinen (127.0.0.1), "
    "så mobil kanskje kommer senere."
)
BILDENE_PAA_MOBIL = (
    "docs/appen/mobil/oversikten-390-demo.png",
    "docs/appen/mobil/notatene-brfe-390-demo.png",
    "docs/appen/mobil/investorsiden-brfe-390-demo.png",
    "docs/appen/mobil/boersometeret-390-demo.png",
    "docs/appen/mobil/folg-en-aksje-390-demo.png",
)
# Gjennomgangen av svarene 05.11 kl. 14:29: stil.css, hjelpetekster.py og
# boersometer.py (STORSYMBOL_EM). Bildene ble tatt paa nytt og er byte for byte de samme.
# Story 10.2i: demotekstene med promptversjon 4, i demo_ki_tekster.json. Bildene ble tatt
# paa nytt: ved 1280 px byte for byte de samme, og ved 390 px piksel for piksel.
# Gjennomgangen av 10.2i (ECH1): demotekstene laget paa nytt. Bildene ved 1280 px
# ble tatt paa nytt og er byte for byte de samme; 390 px er samme side og ikke tatt paa nytt.
# Story 10.2i, svarene 5.11 kl. 19:13 og 23:36: dagene.py og app.py. Alle bildene
# ble tatt paa nytt og er byte for byte de samme.
# Story 10.2i b: dagene.py, hjelpetekster.py og demotekstene. Alle bildene ble tatt
# paa nytt og er byte for byte de samme.
# Story 10.2i c: demo_ki.py, hjelpetekster.py og demotekstene. Alle bildene ble
# tatt paa nytt og er byte for byte de samme.
# Story 10.2i d: hjelpetekster.py og demotekstene. Alle bildene ble tatt paa nytt
# og er byte for byte de samme.
# Gjennomgangen av 10.2i (andre runde): dagene.py, app.py, hjelpetekster.py og
# demotekstene. Alle bildene ble tatt paa nytt og er byte for byte de samme.
# Gruppens svar 6.11 kl. 09:55, 1: dagene.py og hjelpetekster.py. Alle bildene ble
# tatt paa nytt: ved 1280 px byte for byte de samme, og ved 390 px piksel for piksel.
# Gruppens svar 6.11 kl. 09:55, 2: dagene.py. Bildene av børsometeret og Min liste
# ble tatt paa nytt: ved 1280 px byte for byte de samme, og ved 390 px piksel for piksel.
# Gjennomgangen av svarene 6.11 kl. 09:55: hjelpetekster.py. Alle bildene ble tatt paa
# nytt: ved 1280 px byte for byte de samme, og ved 390 px piksel for piksel.
# Gruppens svar 6.11 kl. 11:15, 1: dagene.py. Bildene av børsometeret og Min liste
# ble tatt paa nytt og er byte for byte de samme, ogsaa ved 390 px.
# Gruppens svar 6.11 kl. 11:15, 2: dagene.py og hjelpetekster.py. Alle bildene ble
# tatt paa nytt og er byte for byte de samme, ogsaa ved 390 px.
# Gjennomgangen av svarene 6.11 kl. 11:15 (BH2): hjelpetekster.py. Alle bildene ble
# tatt paa nytt og er byte for byte de samme, ogsaa ved 390 px.
# Story 8.2c: graf.py, den smale grafen. Bildene av børsometeret og Min liste ble tatt
# paa nytt og er byte for byte de samme, ogsaa ved 390 px.
# Story 8.2c: app.py, aksje.html, stil.css og hjelpetekster.py. Alle bildene ble tatt paa
# nytt og er byte for byte de samme, ogsaa ved 390 px.
# Gjennomgangen av 8.2c: graf.py, app.py og aksje.html. Bildene av børsometeret og Min liste
# ble tatt paa nytt og er byte for byte de samme, ogsaa ved 390 px.
# Story 10.9: stil.css, hjelpetekster.py, dagene.py, app.py og demotekstene. Alle
# bildene ble tatt paa nytt og er byte for byte de samme, ogsaa ved 390 px.
# Gjennomgangen av 10.9: hjelpetekster.py og demotekstene. Alle bildene ble tatt
# paa nytt og er byte for byte de samme, ogsaa ved 390 px.
# Story 2.16 og 8.20c: boersdag.py, markedsoversikt.py, perioder.py, graf.py,
# app.py, index.html og hjelpetekster.py. Alle bildene ble tatt paa nytt. Min
# liste har «Sammenlign siste børsdag med» (U101) og samme hoeyde; de andre er
# byte for byte de samme, ogsaa ved 390 px.
# Gjennomgangen av 2.16: boersdag.py, markedsoversikt.py og tilstand.py. Alle bildene
# ble tatt paa nytt og er byte for byte de samme, ogsaa ved 390 px.
# Story 8.20a: _perioder.html, perioder.py, app.py, stil.css og hjelpetekster.py.
# Alle bildene ble tatt paa nytt med DevTools-protokollen. Toppen av oversikten
# er byte for byte den samme; de fire andre viser datoen, pilene og «Vis dagen».
# Ved 390 px er bildet tatt med bredden 390 i protokollen, ikke med en iframe.
# Gjennomgangen av 8.20a: perioder.py, _perioder.html, boersometer.html, app.py,
# hjelpetekster.py og aksje.html. Alle bildene ble tatt paa nytt og er byte for byte de samme, ogsaa ved 390 px.
# Story 8.20b: boersometer.py, boersometer.html, stil.css, hjelpetekster.py, graf.py,
# aksje.html og app.py. Alle bildene ble tatt paa nytt med DevTools-protokollen.
# Toppen av oversikten, Min liste og oversikten ved 390 px er byte for byte de samme;
# de to av børsometeret viser kortene, bransjeoverskriftene og tabellen fra 8.20b.
# Gjennomgangen av 8.20b: boersometer.html, stil.css, hjelpetekster.py og app.py. Alle
# bildene ble tatt paa nytt. De to av børsometeret er nye (rammen og grensene i kortet);
# de tre andre er byte for byte de samme.
# Story 3.4h: skriftene for sidene i demoen i src/static/fonts/ og stil.css. Alle
# bildene ble tatt paa nytt med DevTools-protokollen og er byte for byte de samme.
# Story 2.11: lista fra basen og «ikke i lista» (app.py, lagring_sqlite.py, oversiktsdata.py,
# markedsoversikt.py, aksjedetalj.py, historikk.py, tilstand.py, hjelpetekster.py og 0009).
# Alle bildene ble tatt paa nytt med DevTools-protokollen og er byte for byte de samme,
# ogsaa etter gjennomgangen.
# Story 2.12: «Dine egne aksjer», «Din egen liste» og merkene «Egen» og «Utenfor målingen»
# (index.html, _egne.html, app.py, valg.py, demo.py, hjelpetekster.py og stil.css). Alle
# bildene ble tatt paa nytt med DevTools-protokollen. Min liste og oversikten ved 390 px er
# nye, fordi delene staar der; de andre er byte for byte de samme. Bildet av «Din egen
# liste» er nytt.
# Story 8.10: knappen «Innstillinger» i stripa og «Vis hjelp» (_ramme.html, _hjelp.html,
# app.py, innstillinger.py og stil.css). Alle bildene ble tatt paa nytt med DevTools-protokollen,
# og alle viser knappen; hoeydene er de samme.
# Story 8.10b: «Vis KI-tekst» i Innstillinger (app.py og innstillinger.py). Alle bildene ble
# tatt paa nytt med DevTools-protokollen og er byte for byte de samme.
# Flettingen av 2.11 (med 10.6) inn i 2.12: avtrykkene er regnet ut paa nytt. Alle bildene
# ble tatt paa nytt med DevTools-protokollen. Bare oversikten ved 390 px er ny (4120 px hoey);
# de andre er byte for byte de samme.
# Flettingen av 2.12 (med main) inn i 8.10: avtrykkene er regnet ut paa nytt. Aksjesiden, oversikten
# ved 390 px og investorsiden er nye med «Innstillinger» i stripa; de andre er byte for byte de samme.
# Flettingen av 8.10 (med 2.12 og main) inn i 8.10b: avtrykkene er regnet ut paa nytt. Alle
# bildene ble tatt paa nytt og er byte for byte de samme.
# Story 8.11: filteret på signalet og de ferdige listene (index.html, _egne.html, app.py og stil.css).
# Alle bildene ble tatt paa nytt med DevTools-protokollen. Oversikten, Min liste og «Din egen
# liste» er nye; de andre er byte for byte de samme.
# Flettingen av 2.12 (med main) inn i 8.11: avtrykkene er regnet ut paa nytt. Alle bildene ble tatt
# paa nytt; bare oversikten ved 390 px er ny (4240 px), de andre er byte for byte de samme.
# Flettingen av 8.10b (med svaret kl. 10:23 og main) inn i 8.11: avtrykkene er regnet ut paa nytt.
# Alle bildene ble tatt paa nytt med DevTools-protokollen, med de samme hoeydene. Aksjesiden, toppen av
# oversikten, boersometeret og investorsiden er som i 8.10b, «Din egen liste» som i 8.11, og
# oversikten og Min liste ved 1280 px og oversikten ved 390 px er nye, med filteret og «Innstillinger».
# Story 8.11b: omsetningsregning.py bak bildene, og «Din egen liste» med de ni ferdige listene i
# demoen (1432 px). Alle bildene ble tatt paa nytt; de andre er byte for byte de samme.
# Gjennomgangen av 8.11b: teksten under «Start fra en ferdig liste» er rettet (BH1, VG4), saa «Din
# egen liste» er tatt paa nytt (fortsatt 1432 px); de andre er byte for byte de samme.
# Flettingen av 8.11 (med 8.10b, svaret kl. 10:23 og main) inn i 8.11b: avtrykkene er regnet ut paa nytt,
# og alle bildene er tatt paa nytt med DevTools-protokollen, med de samme hoeydene. «Din egen liste» er
# som i 8.11b (1432 px), og de andre er som i 8.11.
# Story 8.22: faste bransjer, «Følg en aksje» med hele lista, «Din egen liste» som tre stegkort og
# sju oppdiktede selskaper til i demoen (_egne.html, folg.html, app.py, valg.py, ferdige_lister.py,
# demo.py, hjelpetekster.py og stil.css). Alle bildene ble tatt paa nytt med DevTools-protokollen.
# «Din egen liste» er ny (1628 px, med stegkortene og 11 ferdige lister); de andre er byte for byte de samme.
# Gjennomgangen av 8.22: ferdige_lister.py, valg.py, folg.html, hjelp.js og stil.css, og det nye
# bildet av «Følg en aksje» (VG2). Alle bildene ble tatt paa nytt; de andre er byte for byte de samme.
# Tillegg 4 til 8.22 (svaret 10.11 kl. 22:50): steg 2 i «Din egen liste» (_egne.html, app.py, valg.py og
# stil.css). Alle bildene ble tatt paa nytt; «Din egen liste» er ny (1634 px), de andre er byte for byte de samme.
# Gjennomgangen av tillegg 4: _egne.html, app.py og valg.py. «Din egen liste» er ny (1714 px); de andre er
# byte for byte de samme.
# Flettingen av main (8.21 og brukertesten 10.11) inn i 8.22: alle bildene ble tatt paa nytt. Notatene i
# Min liste er nytt med samme hoeyde; de andre er byte for byte de samme.
# Flettingen av main (8.24) inn i 8.22: alle bildene ble tatt paa nytt. Notatene i Min liste er nytt med
# samme hoeyde (1346); de andre er byte for byte de samme.
# Story 10.10: demotekstene i de nye formene, ki_dagen.py, dagsgrunnlag.py, ki_visning.py og
# hjelpetekster.py. Alle bildene ble tatt paa nytt med DevTools-protokollen. Aksjesiden og oversikten
# ved 390 px er nye; de andre er byte for byte de samme.
# Story 10.10, tillegget kl. 17:21 og Gemma-tekstene: app.py, dagsgrunnlag.py, index.html, stil.css og
# demotekstene. Bildene er tatt paa nytt; bare oversikten ved 390 px er ny (4810 px).
# Flettingen av main (3.6 og 8.22) inn i 10.10: avtrykkene er regnet ut paa nytt, og bildene er tatt paa
# nytt og er byte for byte de samme. notatene-brfe-390-demo.png er som paa main (8.22), fordi den klippes
# ut med en fremgangsmaate dette vinduet ikke har.
# Flettingen av main (8.25) inn i 10.10: avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt med
# tilbudet om omvisningen besvart, som i 8.25. Aksjesiden og oversikten ved 390 px (4810 px) har Gemma-teksten.
# Story 10.10, svaret kl. 19:30: ki_dagen.py, ki_eksempel.py og teksten om dagen. Bildene er tatt paa nytt;
# bare oversikten ved 390 px er ny, med samme hoeyde.
# Story 3.7: linja om en dag uten modell i app.py, ki_visning.py, aksje.html og index.html, bare i den
# ekte versjonen. Alle bildene ble tatt paa nytt med DevTools-protokollen og er byte for byte de samme.
# notatene-brfe-390-demo.png er som paa main (8.22): utklippet ga et annet bilde ogsaa med koden paa
# a93c668f, uten endringene i 3.7, saa avviket ligger i fremgangsmaaten, som i 10.10.
# Story 8.26, tilleggene 5–20: avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt.
# Flettingen av main (8.26) inn i 3.7 13.11: avtrykkene er regnet ut paa nytt. Bildene ble tatt
# paa nytt og er byte for byte de samme.
# Story 10.11: avtrykkene er regnet ut paa nytt (hjelpetekster.py og demo_ki_dagen.json). Alle bildene er
# tatt paa nytt, og bare oversikten ved 390 px er ny. notatene-brfe-390-demo.png er som paa main, fordi
# den klippes ut med en fremgangsmaate dette vinduet ikke har, som i 10.10; den viser ikke teksten om dagen.
# Flettingen av main (3.7) inn i 10.11 13.11: avtrykkene er regnet ut paa nytt, og bildene er tatt
# paa nytt. Bare oversikten ved 390 px er ny (teksten om dagen i demoen).
# Story 8.27 med flettingen av main (8.26, 3.7 og 10.11) 13.11: «Mine notater» i raden øverst og panelet
# (_ramme.html, _notatpanel.html, app.py, hjelp.js, hjelpetekster.py og stil.css), og sju knapper på én rad
# fra 1056 px (gruppens svar 13.11 kl. 10:18). Avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt.
# Story 8.19: neste henting i stripa (_ramme.html, app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py,
# index.html og aksje.html). Avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt og er byte for byte
# de samme, fordi demoen ikke viser linja. notatene-brfe-390-demo.png er som paa main, som i 10.10.
# Gjennomgangen av 8.19 (ECH4, ECH7): markedsoversikt.py og hjelpetekster.py. Bildene er byte for byte de samme.
# Story 8.19, spoersmaal 8–10: avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt og er byte for byte de samme.
# Flettingen av main (8.27, 3.7 og 10.11) inn i 8.19 13.11: avtrykkene er regnet ut paa nytt. Bildene ble
# tatt paa nytt og er byte for byte de samme.
# Story 8.28 med flettingen av main (8.26, 8.27, 3.7, 10.11 og 8.19) 13.11: «De 15 mest omsatte»
# først i steg 3 i «Din egen liste» (app.py, ferdige_lister.py, _egne.html, ferdig_liste.html og
# hjelpetekster.py). Avtrykkene er regnet ut paa nytt, og alle bildene er tatt paa nytt. «Din egen
# liste» er ny og 1763 px hoey, og «Mine notater» i Min liste er ny fordi delen staar lenger ned;
# resten er byte for byte de samme.
# Story 8.29: _egne.html, eodhd_demo.html og stil.css, med flettingen av main (8.27 og 10.11) 13.11.
# Avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt: min-liste-demo.png og notatene-brfe-demo.png
# (investorknappen står over «Mine notater») er nye, de andre byte for byte de samme.
# Tillegg 2 til 8.29 (styrken for én dag som tabellen): _brikker.html, _notat.html, aksje.html og stil.css.
# Avtrykkene er regnet ut paa nytt, og de tre bildene med notatene er nye.
# Flettingen av main (8.19) inn i 8.29 13.11: avtrykkene er regnet ut paa nytt.
# Flettingen av main (8.28) inn i 8.29 13.11: avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt.
# Story 3.3k (tillegg 1): linja nederst sier «Versjon 1 er ferdig.», og avtrykket har
# UNDER_ARBEID_TEKST med. Avtrykkene er regnet ut paa nytt, og bildene er tatt paa nytt: de med
# bunnen av siden er nye (bare linja nederst er endret), de andre byte for byte de samme.
# Story 8.30: de ledige rutene i plassstreken i --dempet-2 (stil.css). Avtrykkene er regnet ut paa
# nytt, og bildene er tatt paa nytt: din-egen-liste-demo.png, som viser streken, er nytt, og de andre
# med streken utenfor bildet er byte for byte de samme.
# Story 2.18: setningen om KI-teksten for en dag i ettertid bare med KI paa (aksje.html).
# Avtrykkene er regnet ut paa nytt, og alle de 18 bildene er tatt paa nytt med skriptet og
# jobblista fra 2.17. Alle er byte for byte de samme, saa ingen bilder er endret.
# Story 9.15: RETNINGENE er tatt bort fra src/dagsgrunnlag.py, som er med bak bildene.
# Avtrykkene er regnet ut paa nytt, og alle de 18 bildene er tatt paa nytt med skriptet og
# jobblista fra 2.17. Alle er byte for byte de samme, saa ingen bilder er endret.
# Story 9.18: malene, stilen, skriptet og hjelpetekstene er endret (HE2, HE3, HE5, HE8, HE9, HE10,
# HE14, HE16, HE17, HE18). Bildene i docs/appen/ er ikke tatt på nytt i denne storyen (instruksjonen:
# bildene blir i scratchpad), og avtrykkene er regnet ut på nytt. Spørsmål til gruppen i
# spesifikasjonen.
# Story 9.19: bildene er tatt på nytt fra grenen i demoen etter 9.18, så det 9.18 sier om
# bildene over, gjelder ikke lenger. Etter de to trinnene i linja, bruddene i bredden på
# boksen og tabellen på minst 709 px ble alle bildene tatt på nytt igjen, to ganger, og var
# byte for byte de samme.
# Story 9.22: knappen ved et notat med salg heter «Slett notatet, kjøpet og salget» (_notat.html),
# som spørsmålet. Avtrykkene er regnet ut på nytt, og alle de 20 bildene er tatt på nytt i demoen,
# to ganger, byte for byte de samme. notatene-brfe-demo.png, notatene-min-liste-demo.png og
# mobil/notatene-brfe-390-demo.png, som viser knappen, er nye; de andre er byte for byte de samme.
# Avtrykkene er regnet ut fra filene bak bildene slik de står på grenen.
# Story 9.25 (svarene på E1, E2, E4 og E6 i UX-dokumentene): index.html, _egne.html, folg.html,
# ferdig_liste.html, app.py, ki_visning.py og hjelpetekster.py. Avtrykkene er regnet ut på nytt, og
# alle de 20 bildene er tatt på nytt i demoen, to ganger, byte for byte de samme. min-liste-demo.png
# («Min liste» i innledningen) og mobil/oversikten-390-demo.png («Modell: gemma4:e4b, lokal») er nye;
# de andre er byte for byte de samme.
# Gjennomgangen av 9.25 (AA2): teksten i steget for «Notater» (hjelpetekster.py). Avtrykkene er
# regnet ut på nytt, og alle de 20 bildene er tatt på nytt, to ganger, byte for byte de samme.
# Story 9.27 (statusene regner dagen): _egne.html, folg.html, app.py, boersdag.py og markedsoversikt.py.
# Avtrykkene er regnet ut på nytt, og alle de 20 bildene er tatt på nytt i demoen 23.11 og er byte for
# byte de samme, fordi statusen står fast i demoen. Etter svarene 23.11 kl. 22:25 (også aksje.html og
# bekreft_fjern.html) er avtrykkene regnet ut igjen, og de 20 bildene tatt på nytt kl. 22:49–22:52, like.
# Story 9.28 (en egen aksje tatt inn uten kurser): _egne.html, aksje_uten_kurser.html, index.html, app.py,
# valg.py, markedsoversikt.py og hjelpetekster.py. Avtrykkene er regnet ut på nytt, og alle de 20 bildene er
# tatt på nytt i demoen 24.11 kl. 01:01–01:02 og er byte for byte de samme: tilstanden finnes ikke i demoen.
# Story 10.13 (G3 og G4 i kodegjennomgangen av v1): app.py, index.html og stil.css. Avtrykkene er regnet ut på
# nytt, og alle de 20 bildene er tatt på nytt i demoen 30.11, to ganger. Første gang var investorsiden ulik,
# andre gang, kl. 16:50–16:51, var alle byte for byte de samme: demoen har ingen aksje som er tatt ut.
# Story 8.33 («Angre» ved hver aksje som fjernes): _egne.html, app.py og stil.css. Avtrykkene er regnet ut på
# nytt 05.12, også etter kommentaren i _egne.html fra gjennomgangen og teksten FULL_ANGRE i valg.py. Bildene er ikke tatt på nytt: demoen har ingen aksje som fjernes, og HTML-en demoen gir for
# adressene bak bildene, er lik før og etter på alt unntatt versjonen i lenken til stil.css. Den nye regelen
# i stilarket treffer bare skjemaet med «Angre» i kortene, som ikke står i demoen uten et ønske.
# Story 2.27 (bransjen rettes uten ønsker): valg.py. Avtrykkene er regnet ut på nytt 06.12. Bildene er ikke tatt
# på nytt: ingen side, mal eller stil er endret, bare hvilke egne aksjer hentingen retter bransjen for.
# Story 8.34 (aksjene som venter): app.py, markedsoversikt.py, hovedindeks.py, valg.py, stil.css, _egne.html,
# aksje_uten_kurser.html, folg.html og index.html. Avtrykkene er regnet ut på nytt 07.12. Bildene er ikke tatt
# på nytt, etter gruppens svar 07.12 kl. 01:13: de tas til slutt, når omvisningen er godkjent. Til da viser
# bildene av oversikten «7 av 15 aksjer» og «Aksjene 15», mens demoen viser «7 av 14 aksjer», linja «Appen
# følger 15. 1 har ikke tall fredag: 1 mangler kurs.» og «Aksjene» uten tall.
# Etter gruppens svar 07.12 kl. 08:45 (rettingene etter gjennomgangen, også aksje.html): avtrykkene er regnet
# ut på nytt igjen, uten nye bilder: gruppen svarte ja til at bildene viser gamle tall til de tas til slutt.
# Linja i demoen er nå «Tabellen har 15 aksjer. 1 har ikke tall fredag: 1 mangler kurs.»
# Story 8.36 (hoppene lander ved «Aksjene»): index.html, app.py, stil.css og hjelpetekster.py. Avtrykkene er regnet ut på
# nytt 07.12. Bildene er ikke tatt på nytt: i Min liste står «Alle / Min liste» nå rett over tabellen og ikke ved
# overskriften, så bildene av Min liste viser det gamle stedet til bildene tas helt til slutt (gruppens svar
# 07.12 kl. 08:45 på spørsmål 5 i 8.34).
# Story 8.35 (gruppens svar 07.12 kl. 20:55 og 21:00), etter at 8.36 er flettet inn: folg.html, aksje.html, index.html,
# app.py, stil.css og hjelpetekster.py. Avtrykkene er regnet ut på nytt 07.12. Bildene er ikke tatt på nytt: demoen
# har 18 aksjer, og «Følg en aksje» viser søket og lista med «Lista er full», mens bildene viser demoen med 15 til
# de tas helt til slutt (gruppens svar 07.12 kl. 01:13 og 08:45).
# Story 8.35 (gruppens svar 07.12 kl. 23:17, spørsmål 12): aksje.html, app.py og hjelpetekster.py, for setningen om
# demoen i hjelpen ved «Signalet forklart». Avtrykkene er regnet ut på nytt 08.12, og bildene er ikke tatt på nytt.
# Story 8.35 (GT1 i gjennomgangen 08.12): folg.html, der teksten om full liste ikke vises som feil. Avtrykket er
# regnet ut på nytt 08.12, uten nytt bilde.
# Story 8.37a (tenkt kjøp og salg tas bort; gruppens svar 07.12 kl. 22:29 på spørsmål 24): app.py, demo.py,
# etterpaa.py, hjelpetekster.py, lagring_sqlite.py, notater.py, stil.css, _notat.html, _notatpanel.html, aksje.html,
# bekreft_slett_notat.html, folg.html, index.html og innstillinger.html. Avtrykkene er regnet ut på nytt 08.12.
# Bildene er ikke tatt på nytt: bildene av notatene viser dem slik de var før 8.37a, med tenkt kjøp og salg, og
# tas samlet etter 8.37c.
# Story 8.37b (notatkortet, med migreringen 0017; gruppens svar 07.12 kl. 22:29 på spørsmål 24 gjelder også her):
# app.py, demo.py, etterpaa.py, lagring_sqlite.py, notater.py, hjelp.js, stil.css, _notat.html, _notatpanel.html,
# aksje.html, bekreft_slett_notat.html, index.html og 0017_notatlinje.sql. Avtrykkene er regnet ut på nytt 08.12.
# Bildene er ikke tatt på nytt: bildene av notatene viser dem slik de var før 8.37a og 8.37b, uten kortet, og
# tas samlet når 8.37c er bygget.
# Story 8.41 (tilbake-lenken sier hvor man kom fra; gruppens svar 08.12 kl. 16:55 og 17:44): app.py, historikk.py,
# _egne.html, _hovedindeks.html, _investorboble.html, _notat.html, _perioder.html, _ramme.html, aksje.html,
# aksje_uten_kurser.html, bekreft_slett_notat.html, boersometer.html, folg.html, index.html og investorside.html.
# Avtrykkene er regnet ut på nytt 08.12. Bildene er ikke tatt på nytt: bildene av aksjesiden viser lenken øverst
# som «Markedsoversikt» uten vinkel, og tas samlet etter 8.37c (docs/appen/bilder.md).
# Gjennomgangen av 8.41 (M1): kilden til hjelpeteksten «selskap» i hjelpetekster.py. Avtrykkene er
# regnet ut på nytt 08.12, uten nye bilder.
# Rettingene etter gjennomgangen av 8.41: app.py, historikk.py, _perioder.html og en kommentar i stil.css.
# Avtrykkene er regnet ut på nytt 08.12, uten nye bilder.
# Story 8.37c: regnet ut på nytt 08.12 og 09.12, også for PR 2, uten nye bilder; det gjelder også
# Innstillinger, «Følg en aksje», børsometeret og Min liste. vis-meg-rundt-demo.png viser
# den gamle omvisningen og tas på nytt når gruppen har godkjent den nye (spørsmål 25).
# Story 8.38, PR 2: omvisning.py etter gruppens svar 10.12 kl. 11:40 på spørsmål 46, flettet inn i
# PR 3 og regnet ut på nytt 10.12, uten nye bilder. Var 1d7526d8..., 16a7162e..., f84e769f...,
# 26814f9a..., 7af39df6..., 738fa27b... og d7989531....
# Story 8.38, PR 3: ki_oppsett.py, app.py og index.html etter gruppens svar 10.12 kl. 11:40 på
# spørsmål 45, regnet ut på nytt 10.12, uten nye bilder. Var ed8dfd13..., 8a7d94d6...,
# a631f2b8..., e09ffa16..., 0bfdb267..., 17382941..., 1c81150f... og 13c6d71f....
# Linjene om spørsmål 45 og 46 over er flettet inn i PR 4 10.12. Var 730e9c17..., 548a3c72..., 931848cd...,
# 5d1f243d..., 56d3dbe4..., 4cdd25ab..., 7b117a4f... og dcea4bb0... i PR 4.
# Story 8.38, PR 4: valg.py etter gruppens svar 10.12 kl. 11:40 på spørsmål 46, regnet ut på nytt
# 10.12, uten nye bilder. Var 21a78dce..., eb79ccbd..., 0d840ca2..., fe0ad7b2..., b0a27e6d...,
# 1890221d... og af298dfa....
# Story 8.38, PR 4: innstillinger.html etter gruppens svar 10.12 kl. 11:40 på spørsmål 43, regnet ut
# på nytt 10.12, uten nytt bilde. Var 28000677... for innstillinger-demo.png.
# Linjene om spørsmål 43–46 over er flettet inn i PR 5 10.12. Var 34b52dd2..., 27688da5...,
# 3971b5dd..., dfd1ba12..., 6b1b0338..., 9ac551d4..., b66d10e3... og 3d308363... i PR 5.
# Story 8.38, PR 2: omvisning.py etter gruppens svar 10.12 kl. 11:40 på spørsmål 46, regnet ut på
# nytt 10.12, uten nye bilder. Var b013e71a..., 9460ee22..., 52739c86..., 548878ad...,
# ca1710b1..., 49b42aa3... og 62731338....
# Story 9.34: src/app.py og src/ki_visning.py, regnet ut på nytt 09.12 og 10.12 som
# AVTRYKK_BAK_AKSJESIDEN, uten nye bilder, og igjen 10.12 for T1.
# Story 8.38, PR 1: main med 9.34 og PRD-sjekken flettet inn 10.12 (gruppens svar kl. 15:32), regnet ut
# på nytt, uten nye bilder. Var 47466811..., 329ea3c0..., b0087348..., 09ce17ca..., 15b63bfe...,
# 07457683... og 468ae8d4... i PR 1.
# Story 8.38, PR 2: PR 1 med main flettet inn 10.12, regnet ut på nytt, uten nye bilder. Var
# 0757a71f..., 34dc8bbc..., 43bd2121..., dec50972..., efd9c1fb..., 40ff7726... og 7cff6d86... i PR 2.
# Story 8.38, PR 3: PR 2 med main flettet inn 10.12, regnet ut på nytt, uten nye bilder. Var
# 6e098c80..., a0dfc424..., 31c1a597..., 1a616f99..., aac2a097..., 8469d9b9... og 6d428d29... i PR 3.
# Story 8.38, PR 4: PR 3 med main flettet inn 10.12, regnet ut på nytt, uten nye bilder. Var
# 54ef9535..., 6f578427..., fd5681d5..., c12868d7..., 90c54100..., 495b2ddf... og 647bad18... i PR 4.
# Story 8.38, PR 5: PR 4 med main flettet inn 10.12, regnet ut på nytt, uten nye bilder. Var
# 218f575b..., df3eeb5e..., 31e7c493..., ff7b6ad7..., 62565335..., 5caa2046... og 1df3f07b... i PR 5.
# Story 8.38, PR 4: valg.py etter gruppens svar 10.12 kl. 15:36, regnet ut på nytt, uten nye bilder.
# Var fc7f5fd4..., e992887b..., c4528ae4..., 7dd95171..., 2262aaba..., d791483b... og 62a4c43e....
# Story 8.38, PR 2: omvisning.py etter gruppens svar 10.12 kl. 15:36, regnet ut på nytt, uten nye
# bilder. Var 7d4a786c..., e9c90fd8..., ee6a1e22..., 97315950..., 97f5233c..., b64cf3f7... og 09c947cc....
# Story 8.38, PR 3: PR 2 med svaret 10.12 kl. 15:36 og main flettet inn 10.12, regnet ut på nytt, uten nye
# bilder. Var db80e882..., 0891763f..., fd0fdaa7..., 22dfcbd2..., 40413c6e..., 56d52684..., f65d7fdb....
# Story 8.38, PR 4: PR 3 med svaret 10.12 kl. 15:36 og main flettet inn 10.12, regnet ut på nytt, uten nye
# bilder. Var b57ea9dc..., 1f801ae4..., 7b46a320..., d8b3e2fd..., e9a2e106..., 6cab9e5d..., 6495c7b6....
# Story 8.38, PR 5: PR 4 med svaret 10.12 kl. 15:36 og main flettet inn 10.12, regnet ut på nytt, uten nye
# bilder. Var 894f935c..., cc7e9bff..., f52aeb35..., 01ab5118..., 89fe7a0a..., e14705d0..., 7cad289a....
# Story 8.39, kursgrafen: regnet ut på nytt 10.12, uten nye bilder. Var 376b84ba..., 02acbdc0..., 7ffa1c51..., 0ab4450e..., daad345d..., a4afffca..., b05897fe... og 1ad47d33....
# Story 8.39, graftittelen: regnet ut på nytt 10.12, uten nye bilder. Var 963bc74e..., b9cf783a..., bf5be7b6..., 24a61212..., 8ae39368..., 657cbd87..., 0cd452a6... og f6defcc4....
# Story 8.39, omvisningen: regnet ut på nytt 10.12, uten nye bilder. Var b478c629..., d8af0cc2..., 89be4ce9..., 8dba0eee..., 1a5c6a1b..., a4dd3777..., 28e43c3e... og 0c67622f....
# Story 8.39, demoen: regnet ut på nytt 10.12, uten nye bilder. Var 21eb4051..., d009808e..., d4424a27..., 61368d75..., a392e882..., 492a3265..., 5a8edfed... og 06cd9e50....
# Story 8.39, Børsometer: regnet ut på nytt 10.12, uten nye bilder. Var 119f032f..., 8562aa1f..., 1fb9b998..., 5119302b..., 511223b5..., 3ad0362d..., ef068ded... og 38ec6aab....
# Story 8.39, hjelpen ved grafen uten setningen om T, B og I: regnet ut på nytt 10.12, uten nye bilder. Var e08c49ef..., bc923fcd..., b77f5e3f..., 666b7831..., 3b8883ff..., 2ab786c3... og aae988f7....
# Story 8.39, B-navnet og den gule streken foran «Grense (Interesse)» (T2 og svaret kl. 11:30): regnet ut på nytt 11.12, uten nye bilder. Var 1c37414d..., 3cadcc08..., d9cb4f08..., 118286a2..., c713be0a..., c3c61d33..., c4682330... og f364e551....
# Story 8.39, «Alle bransjene med minst to aksjer» (T4): regnet ut på nytt 11.12, uten nye bilder. Var 247d01a0....
# Story 8.39, grunnene med «Vis dagen» på Børsometer (T5): regnet ut på nytt 11.12, uten nye bilder. Var 60b3e50f..., 349bee82..., 2b12e8b0..., b418fa59..., b579d645..., 31ecb12c... og e66eb2ff....
# Story 8.39, konstanten for overskriften uten setning og med_og (ECH9 og BL14): regnet ut på nytt 11.12, uten nye bilder. Var 1db596b7..., 45150b31..., 32f39faf..., d1bba640..., 8b3dbb2e..., 936e82be... og 51263dd3....
# Story 8.39, overskriften på Børsometer bare som setning i steg 22 og hjelpen (T6): regnet ut på nytt 11.12, uten nye bilder. Var 01b02034..., fdf37f24..., 038ecae4..., 0205e6fa..., bef06f54..., b1e88d7c..., 7dfa130b... og 3ffe24a5....
# Story 8.39, merkebokstaven og datoen i lappen i 12 px (T7): regnet ut på nytt 11.12, uten nye bilder. Var 48678518..., 8b2d97ed..., c13d1783..., d6b7f3cb..., 6c61287b..., 40f0e44c..., 33a5ff03... og f0887f00....
# Story 8.39, avstandene til navnene fra graf.py (ECH8, BL13, TH19): regnet ut på nytt 11.12, uten nye bilder. Var dd284d87..., dbf7e720..., b8989678..., b00d1a68..., 0e107d93... og f544d3c7....
# Story 8.39, krever på radene for T, B, I og den mørke streken i steg 15 (ECH5): regnet ut på nytt 11.12, uten nye bilder. Var 75c64a79..., a937b8de..., 5f9f1be0..., a26e0ce0..., 94aa3ce0..., 675e1d6e... og fe813f67....
# Story 8.39, tallene i raden for positiv fra tall() (ECH6): regnet ut på nytt 11.12, uten nye bilder. Var 8e1ed30b..., fe48c5f1..., d28221fc..., e7a7d891..., e961aa39..., 63de42c0... og 54403310....
# Story 8.39, en demobase uten justeringsdagen er gammel (ECH4): regnet ut på nytt 11.12, uten nye bilder. Var 91d969e3..., 089e6d37..., 1e06a884..., 46956c8a..., 282a8154..., 97a8686a..., 8d0d9774... og d741a7c3....
# Story 8.39, kommentaren til OVERSKRIFT i perioder.py (BL12): regnet ut på nytt 11.12, uten nye bilder. Var 099a7a37..., ecaf98eb..., 42a87cfb..., 7f447f16..., 1fbadf7e..., 80687720... og 556ddb32....
# Story 8.42, dag for dag og grensen bakover: regnet ut på nytt 10.12, uten nye bilder. Var 1c37414d..., 3cadcc08..., d9cb4f08..., 118286a2..., c713be0a..., c3c61d33..., c4682330... og f364e551....
# Story 8.42, datofeltet viser dagen med en gang: regnet ut på nytt 10.12, uten nye bilder. Var 1e2dcb5b..., 4297d052..., 7d15f8f2..., 2e4eb41f..., 87596b29..., 4d8a252a..., dda001f4... og 4d3c1a72....
# Story 8.42, U144, U142 og egne aksjer: regnet ut på nytt 10.12, uten nye bilder. Var 45610c16..., 9319d313..., 344136b9..., a2938aa8..., 6f8b1b66..., d34b7fab..., bd09501a... og cee76f15....
# Story 8.42, ordlista: regnet ut på nytt 10.12, uten nye bilder. Var 27d9aca0..., 43a01b0c..., 738f96d1..., ff542e9b..., 6f7243fc..., d9b3dbd9... og 8412dbc2....
# Story 8.42, rettingene etter hele kodesettet: regnet ut på nytt 10.12, uten nye bilder. Var 55fbbd22..., d74a3a62..., fd556bf6..., 5b4b6c21..., 6f7a5fe7..., 07215f67..., 84a4849c... og 7e4b7a65....
# Story 8.42, «børsdagene» i «Mer om grafen» etter svaret 11.12 kl. 11:20: regnet ut på nytt 11.12, uten nye bilder. Var 2ae4abf9..., 783ed275..., 86a80535..., bc0c76d8..., 8482566d... og 374fbbbe....
# Story 8.42, steg 18 (steg 17 før 8.39 delte steg 15) med smalere boks og ringen ved «… samlet» (spørsmål 27): regnet ut på nytt 11.12, uten nye bilder. Var 1470bdb6..., 97ffc22a..., 802e03db..., e6b6e492..., 55b8b51e..., ac838c76..., c46a585f... og 477643ed....
# Story 8.42, Blandet i omvisningen og «Følg en aksje» etter ordlista (spørsmål 25): regnet ut på nytt 11.12, uten nye bilder. Var fcda8d78..., 042428b9..., 43c611d2..., 58ba7daf..., f7b55377..., 3379fe89... og 6d030f84....
# Story 8.42, kortene for sjekkene etter ordlista (spørsmål 26): regnet ut på nytt 11.12, uten nye bilder. Var c98e0ba2..., f9ed7840..., 8371131a..., c1a96d72..., b32eeeff..., e2791e75... og ab2d2cb9....
# Story 8.42, main med 8.39 (#214, 12030488) flettet inn 11.12: regnet ut på nytt, uten nye bilder. Var 578187f6..., 56ad0b41..., 742f830a..., 00a67c25..., d5d91d42..., 208ae489..., c8b1dd6e... og b2548cc5... på main, og 6b4b6781..., c78f6278..., 0aeaa12b..., 6d6e3ae8..., 06fb88da..., 2fc8c28a..., e42be8f5... og 1abf84a5... på grenen.
# Story 8.42, tillegg A og B: merkene og ikonene i boksene, og kildelinja: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var e7190d3a..., d1097340..., 7e8aac66..., fa830f35..., 85876d01..., 486967b8..., a6714615... og 2167a01a....
# Story 8.42, tillegg C: datoen i graftittelen og «Kurs (justert)»: regnet ut på nytt 11.12, uten nye bilder. Var c15427ec..., 26009c2b..., b4dd1ad1..., 75c37477..., 95d2ac58..., 823b8995..., c1ac5020... og b36ecbf9....
# Story 8.42, tillegg F: «Til ‹måned›» på linja med pilene: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var b24a821d..., 85acb11e..., 3954936b..., 0d012c18..., 8cee292a..., 5d7cde41..., 7bd070d8... og 4f449fe7....
# Story 8.42, tillegg D: «Mer om grafen» i rader: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var 42c8b7e6..., a9a21c07..., f0fdc9a8..., c852bd5e..., 933a86dc..., 3ca6f550..., c012a70c... og ed4415e7....
# Story 8.42, rettingene etter testene for tilleggene: regnet ut på nytt 11.12, uten nye bilder i docs/appen/. Var 9625a698..., e4643a0e..., 8a67122f..., 15350fcd..., c1398c9c..., ade412bb..., 3b0dffd8... og 70c50d3c....
# Story 8.42 (spørsmål 31, gruppens svar 11.12 kl. 20:20): linja over KI-teksten og «Om sjekkene». Var f46b98c9..., 4ca8dd3b..., 4fb99c38..., b8561b0b..., bc4e992d..., ddea4a3d... og 500a3dca....
# Story 8.42 (spørsmål 33, gruppens svar 11.12 kl. 20:20): «børsdagene» i raden for trenden. Var a3acce60..., 1688002d..., 8696cb4d..., 5c4f00d2..., e1e9c7ce... og 470e82de....
# Story 8.42 (spørsmål 35, gruppens svar 11.12 kl. 20:20): «justert for utbytte og splitt» i etiketten til grafen. Var 5d7cb907..., 8b128acb..., 670d61ae..., 272b6dd0..., ed3593d0..., b95c8629... og a7fe86c4....
# Story 8.42 (regel 13): «Signalet er lagret fra» står også når ingen dag i grafen har signal. Var d18ce3f2..., 3ab98309..., 47eaa691..., c0520a24..., 64f5bc13... og 923eff88....
# Story 8.42 (CI): variablene i den ene :root-regelen og velgerne for «Mer om grafen» skrevet ut. Var ac82e30c..., cb2cd9e1..., 5d25a085..., a062a9c0..., ddedb408..., 59274302..., 06a227d7... og 879e831c....
# Story 8.42, gjennomgangen 11.12, L1 (linja om grensen bakover én gang): regnet ut på nytt 12.12, uten nye bilder. Var a3763099..., 5e25e255..., 83e08150..., 6533b5e5..., f507f472... og e21460ae....
# Story 8.42, gjennomgangen 11.12, L3 («ganger» i raden for Interesse): regnet ut på nytt 12.12, uten nye bilder. Var 4a88a5b1..., b609a177..., 703e303c..., 05d6174c..., 24567006... og 3e0ee9b8....
# Story 8.42, gjennomgangen 11.12, L4 (hjelpen «Kurs (justert)» nevner splitten): regnet ut på nytt 12.12, uten nye bilder. Var c680d110..., 2653fd9a..., 432f5ead..., 395436db..., d27e5035..., 96f89fa4... og 82c4f892....
# Story 8.42, gjennomgangen 11.12, L5 («snittet de siste … børsdagene» i omvisningen): regnet ut på nytt 12.12, uten nye bilder. Var 1e39a785..., 6541b1e5..., 58cbebe8..., 2a56d365..., cfc89b97..., 5710293b... og 9910422e....
# Story 8.42, gjennomgangen 11.12, L6 (forklaringen over kalenderen som rader): regnet ut på nytt 12.12, uten nye bilder. Var 3982855d..., 003d7a4f..., 542bea2d..., 444a1ebf..., db96eb0e..., 7b0c9241..., 4bc47431... og 45ade776....
# Story 8.42, gjennomgangen 11.12, L9 (Børsometer regner første dag med signal som oversikten): regnet ut på nytt 12.12, uten nye bilder. Var c2148840..., 756579e4..., 8a2b021b..., 14a9b5e6..., 9f7a8259..., 54212126... og 0ed7c250....
# Story 8.42, gjennomgangen 11.12, L7 (raden for hver tekst etter «–» over kalenderen): regnet ut på nytt 12.12, uten nye bilder. Var eb3bfdea..., 133e9bdf..., 4ef9250d..., 6561e39e..., b3af5166..., 8ebc7541... og 847175f5....
# Story 8.42, gjennomgangen 11.12, L8 (brikkene T, B og I i kortene for sjekkene): regnet ut på nytt 12.12, uten nye bilder. Var 1e0e9ddb..., f1e83c39..., c1ff0dff..., 4da3a0e8..., 5cc7a103... og 39aa2903....
# Story 8.42, gjennomgangen 11.12, T1 og L2 (terskelen over radene, og bare retningene grafen har): regnet ut på nytt 12.12, uten nye bilder. Var 9fff903b..., cca1f44d..., dc36fe57..., 92ac75ac..., de13dc70... og 19d8ea5e....
# Story 8.42, gjennomgangen 11.12, T2 (kravene fra FR-202 i «Mer om grafen»): regnet ut på nytt 12.12, uten nye bilder. Var bc4f4bd2..., 48c961fb..., 07eb41b7..., 63feb852..., 0a5f1fd3..., cb788633... og d72a5189....
# Story 8.42, gjennomgangen 11.12, T1 (eget navn på retningene i grafen): regnet ut på nytt 12.12, uten nye bilder. Var 902be74a..., e23af962..., 07755343..., f5ed0aa0..., 3d5a8d55... og 2b8262c7....
# Story 8.42, gjennomgangen 11.12, T4 (én dato for når signalet begynner): regnet ut på nytt 12.12, uten nye bilder. Var 5342fe61..., 23e4dd99..., db2362eb..., e8df5381..., 42b172d3..., 2a1fcaf4... og 2d9369ad....
# Story 8.42, gjennomgangen 11.12, T5 (ordlista og vakten: «vanlig» for «median», «ga +1» for «pekte opp»): regnet ut på nytt 12.12, uten nye bilder. Var c184c72b..., 8f8717ce..., 544bbdec..., 7994cfb6..., 54fc1d3b..., 130e4cf1... og f5c6a48b....
# Story 8.43, filteret i tre nivåer (AK1–AK5): regnet ut på nytt 12.12, uten nye bilder. Var bd000276..., 43b2a029..., 4a3c85e8..., 75b04cb6..., 2c76c0bc..., 6fb8c452..., faedf92a... og 6a78e529....
# Story 8.43, linja under «Målt omsetning» og hjelpen om nivåene (AK8, AK9): regnet ut på nytt 12.12, uten nye bilder. Var ac9583f5..., 0b8f8d2b..., 029d2dad..., 0c016de3..., b330d8f1..., 473d9bf5... og b54caa97....
# Story 8.43, Vikvåg Forbruk med 4,0 MNOK i demoen (AK11): regnet ut på nytt 12.12, uten nye bilder. Var 340cda22..., 111a962e..., c0da591f..., 5e96a81c..., 5e594d59..., c9d90986..., c9d2b84e... og f54f3617....
# Story 8.43, gjennomgangen 12.12, L3 (OMSETNINGSFILTER er tatt bort): regnet ut på nytt 12.12, uten nye bilder. Var cf49cee6..., 259d7348..., f69e4bf3..., 225d4a41..., 8c540116..., d13ead27... og 64a8dabd....
# Story 8.43, gjennomgangen 12.12, L1 (hel_mnok i linja og hjelpen): regnet ut på nytt 12.12, uten nye bilder. Var 945cb53a..., a3071631..., 9f0b0b36..., 3071c06d..., bbca30bf..., 90eb560a... og 1a23ce8a....
# Story 8.43, gjennomgangen 12.12, L2 (den nedre grensen mellom 0 og 32): regnet ut på nytt 12.12, uten nye bilder. Var 62a191d8..., 237e0f37..., 02123c25..., bc7876ee..., 82f57659..., 72b3ca84... og 77e04939....
# Story 8.43, gjennomgangen 12.12, BL11 (32 MNOK i hjelpen om nivåene): regnet ut på nytt 12.12, uten nye bilder. Var 4eb9f411..., 93c1a654..., aa5be46e..., 8e817c7b..., 08033928..., 9589d2c4... og 7a1ff71a....
# Story 8.43, gjennomgangen 12.12, L10 (kommentaren over DEMOBOERSEN): regnet ut på nytt 12.12, uten nye bilder. Var 68e5f4ed..., 110b6a40..., 0419f735..., 8371d01e..., 15f9fc46..., 5089f340..., cd5008a6... og 3b212de1....
# Story 8.48, rekkefølgen i to deler og tekstene uten «trykk» (omvisning.py): regnet ut på nytt 14.12, uten nye bilder. Var 1945860e..., e8b598f7..., 5568634d..., ae7ffb9a..., dfb63fbe..., 067e13df... og 87a08ea5....
# Story 8.48, delene, valgsteget, knappene, valget under «Omvisning», laget over siden og de tre gangene (hjelp.js og stil.css): regnet ut på nytt 14.12, uten nye bilder. Var fbf79c88..., 15f002b6..., 97d7c0a4..., 7a7dd0e1..., 67fec2cd..., 1aa66c9c..., 2f713daa... og 74fbc832....
# Story 8.48, selvåpningen slutter bare etter «Utforsk selv» eller «Fortsett til del 2» (svaret 14.12 kl. 01:08): regnet ut på nytt 14.12, uten nye bilder. Var fff48870..., fa7df1ea..., aa0da4cf..., bbbbe24c..., 63eae9cf..., 0a49593b..., 6014f6ee... og 3226dd80....
# Story 8.48, gjennomgangen 14.12, M2 (b): lyttere i fangstfasen i stedet for laget over siden (hjelp.js og stil.css): regnet ut på nytt 14.12, uten nye bilder. Var 383e0cb5..., d774f1d8..., 66b6cb00..., 3a6458fd..., eaf45eba..., 5d20d358..., 47594fbb... og 14a7035f....
# Story 8.48, gjennomgangen 14.12, L1: fokus til knappene etter Tab og Shift+Tab (hjelp.js): regnet ut på nytt 14.12, uten nye bilder. Var 417c80e9..., 80a066a9..., 2fc4b43e..., 6bc876f1..., 92af17c6..., 740cbb4a..., e1fe6438... og bc7e0488....
# Story 8.48, gjennomgangen 14.12, L4: aria-modal false i steg 3 (hjelp.js): regnet ut på nytt 14.12, uten nye bilder. Var e21094e1..., b1e7d362..., 894675c2..., b0de625c..., 4e2beb47..., c407a7ef..., edb6c250... og 3ac07263....
# Story 8.48, gjennomgangen 14.12, L6: «‹ Min liste» i steg 22 (omvisning.py): regnet ut på nytt 14.12, uten nye bilder. Var fb40720a..., 6d5c5c24..., bfe0747a..., 60c0547d..., 1af7f31e..., c06296de... og 3e31e066....
# Story 8.48, gruppens svar 14.12 kl. 10:50, spørsmål 11: avslutt til høyre (stil.css): regnet ut på nytt 14.12, uten nye bilder. Var 85698c0a..., a5567ff9..., 3512f0d0..., bfb27d7d..., dc05731a..., 35fd071a..., 024ba84e..., ba585084...
# Story 8.48, gruppens svar 14.12 kl. 10:50, spørsmål 10: nøklene for hver versjon fra 8.44 (hjelp.js, app.py og _ramme.html): regnet ut på nytt 14.12, uten nye bilder. Var 4c63984c..., cf170bef..., 315b108b..., e0efc5f7..., e62e7cc5..., 3038ac74..., 5e66c414..., 56e5b94b...
# Omvisningen, steg 1 og 2 (gruppens svar 14.12 kl. 12:50, omvisning.py): regnet ut på nytt 14.12, uten nye bilder. Var 899ff502..., 34eacfc8..., 4871c11f..., fe776244..., e9850ae1..., e8e5ac65..., 77971be1...
# Story 8.46, den nyeste lista over Oslo Børs (hjelpetekster.py): regnet ut på nytt 13.12, uten nye bilder. Var 1945860e..., e8b598f7..., 5568634d..., ae7ffb9a..., dfb63fbe..., 067e13df... og 87a08ea5....
# Story 8.46, lista hentes når den mangler (valg.py): regnet ut på nytt 13.12, uten nye bilder. Var a3efbc8a..., 9e5c5ab4..., 68c41ea2..., 671d0270..., 4090d0ad..., 6e1b243f... og 0d9eb332....
# Story 8.46, teksten når lista over Oslo Børs er tom (app.py, folg.html og _egne.html): regnet ut på nytt 13.12, uten nye bilder. Var 66357926..., 15f002b6..., 24b6a88f..., 115f279a..., dd467736..., 5696bddc..., 35d2ca0c... og fdae6162....
# Story 8.46, treff fra starten først i søket (ferdige_lister.py, app.py og hjelp.js): regnet ut på nytt 13.12, uten nye bilder. Var b35c933b..., 47f6bb3e..., 7da2cd08..., 8e7491ce..., 4e372652..., 4f4dad42..., f1abb241... og 7376cc0e....
# Gjennomgangen av 8.46, T10 (datoen for lista over Oslo Børs bare i den ekte versjonen, hjelpetekster.py og app.py): regnet ut på nytt 14.12, uten nye bilder. Var 12cb1752..., 82bd1fa5..., 22ff7e5e..., 6c4f23ec..., bf877bdc..., 26984990..., e4eaa890... og 8a4ffe97....
# Fletting av main med 8.51 og 8.48 inn i 8.46 (hjelpetekster.py, valg.py, app.py, folg.html, _egne.html, ferdige_lister.py og hjelp.js fra 8.46): regnet ut på nytt 14.12, uten nye bilder. Var 899ff502..., 1bec4934..., 34eacfc8..., 4871c11f..., fe776244..., e9850ae1..., e8e5ac65... og 77971be1....
# Gjennomgangen av 8.46, T5: hjelpen følger tabellen uten en lagret liste (hjelpetekster.py, boerslista.py og app.py): regnet ut på nytt 14.12, uten nye bilder. Var 51694582..., 21a93416..., 6ebf13cd..., f530be02..., 7164cef2..., bd1bd0a9..., 32171bf0... og 8ebbff35....
# Story 8.46, boerslista.py er med bak sidene, fordi app.py importerer den (test_avtrykket_dekker_modulene_appen_og_demoen_importerer): regnet ut på nytt 14.12, uten nye bilder. Var 65499b06..., f89f2cae..., bc9acd91..., 6714c363..., e53ae715... og a7d6f4c0....
# Fletting av main med #222 inn i 8.46 (omvisning.py fra #222, boerslista.py, hjelpetekster.py og app.py fra 8.46): regnet ut på nytt 14.12, uten nye bilder. Var 559a2514..., 1bec4934..., c0281001..., 933a5452..., b19deb97..., 247ed036..., f7e325ed... og 597816a1....
# Fletting av main med #224 (U140, stil.css og hjelp.js) inn i 8.46: regnet ut på nytt 14.12, uten nye bilder. Var 39c1659f..., 80d23b22..., 93915e28..., 920bca20..., 139a6333..., 663423d3..., 273e80ff..., 74105ce5...
# «Din egen liste» i begge versjonene (gruppens svar 14.12 kl. 15:10, _egne.html og stil.css): regnet ut på nytt 14.12, uten nye bilder; bildene tas i bilderunden (svaret kl. 15:05). Var cc3e64ee..., 0e9afa71..., 1baba528..., 064cb78d..., 74a04b9a..., 67432378..., 83984beb..., 0f0ddfd3...
# Fletting av main med 8.46 (e051fc10) inn i 8.47 (app.py fra 8.46 og 8.47): regnet ut på nytt 14.12, uten nye bilder. Var 74a04b9a..., 1baba528..., 064cb78d..., 1baba528..., 74a04b9a..., cc3e64ee..., 67432378..., 064cb78d..., cc3e64ee..., 67432378..., 064cb78d..., 83984beb..., 064cb78d..., 064cb78d..., 67432378... og 0f0ddfd3....
# Story 8.52, knappene i månedsvalget med fast bredde (gruppens svar 15.12 kl. 08:52 og 08:55, stil.css): regnet ut på nytt 15.12, uten nye bilder.
# Story 4.4, reserveteksten og promptversjon 8 og dag-4 (gruppens svar 18.12 kl. 22:45 og 22:47; filene i src/ som storyen endrer): regnet ut på nytt 18.12, uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 2290ced3..., 8ce0bc49..., 424811e1..., 2addeab2..., 7419dd39..., 0c1bc1ee..., 82bd490f... og 05270ef2....
# Gruppens prøve av 4.4, merkelappene i promptene (gruppens svar 19.12 kl. 16:45 og 16:50 (2); ki_prompt.py, ki_dagen.py og demo_ki.py): regnet ut på nytt 19.12, uten nye bilder, fordi demoen viser tekstene som er laget med versjon 7 og dag-3, og de står. Var 94202908..., 0e2e4eec..., c59be0d7..., 95ea8f52..., e824d6e0... og c998a4e8....
# Story 4.4, dag-5 og setningen om reserveteksten i hjelpen (gruppens svar 20.12 kl. 18:55, a, c og d; ki_dagen.py, demo_ki.py, hjelpetekster.py, app.py og malene): regnet ut på nytt 20.12, uten nye bilder, fordi demoen viser dagteksten fra dag-3 og setningen bare står i den ekte versjonen. Var 755d81d2..., 7d8bcb72..., bb429f2a..., f1b1bfac..., ab70f0b9..., 4eebd3b8..., 98790cd3... og 5510abd7....
# Story 2.29, AHTS i BRANSJE (ferdige_lister.py, gruppens svar 19.12 kl. 20:00): regnet ut på nytt 19.12 på main, uten nye bilder. Var 2290ced3..., 8ce0bc49..., 424811e1..., 2addeab2..., 0c1bc1ee..., 82bd490f... og 05270ef2....
# Fletting av main med 2.29 (d11a955f) inn i 4.4 (ferdige_lister.py fra 2.29, og filene 4.4 endrer): regnet ut på nytt 20.12, uten nye bilder. Var verdiene på 4.4 (2692c2be..., 33c99fc3..., e1db6e20..., 7929e88a..., 987e8e09..., 1558a582..., 525314d6... og 688c8680...) og på main (7a236776..., 353101b8..., a9120fa5..., 4b6b7645..., 7419dd39..., 9e221fe8..., 07dab785... og 54f3d95b...).
# Story 8.53, «De 18 mest omsatte» og linja om Min liste, med rettingene etter gjennomgangen (gruppens svar 20.12 kl. 21:20, 21:23, 23:34 og 23:40; ferdige_lister.py, valg.py, dagsgrunnlag.py, ki_oppsett.py, app.py, hjelpetekster.py, _ki_oppsett.html og ferdig_liste.html): regnet ut på nytt 20.12 etter rettingene, uten nye bilder; bildene tas i neste bilderunde (issues.md). Var b4dcf820..., 8115665d..., 9b3fbbaf..., c4b1a972..., 987e8e09..., 88a4cf23..., b9d2c29b... og 1a83cd6c....
# Story 8.54, de små rettingene etter 4.4 (gruppens svar 20.12 kl. 21:57, d, e, f, g og h; tallformat.py, ki_oppsett.py, ferdige_lister.py, app.py, index.html, ferdig_liste.html og stil.css): regnet ut på nytt 21.12 etter g og h, uten nye bilder; bildene tas i neste bilderunde (issues.md). Var d708bac4..., 0ffc6cae..., 4b00a7a0..., e453a360..., 4144a0a1..., dfe6b35f..., ab8b76cb... og b978e45e....
# Story 8.54, rettingene etter gjennomgangen og svaret om innledningen (gruppens svar 21.12 kl. 17:31 og 17:51; app.py, ki_dagen.py, ki_oppsett.py, ferdig_liste.html og stil.css): regnet ut på nytt 21.12 til slutt, etter alle rettingene (AK1), uten nye bilder; bildene tas i neste bilderunde (issues.md). Var 1f5809a0..., f812f113..., d27acc37..., 2d6af3f7..., 9012f014..., d986c287..., 76b00674... og 27582cab....
# Rettet 2026-12-22 (story 2.28, gruppens svar kl. 20:21): avtrykkene er regnet
# på nytt fordi src/lagring_sqlite.py er endret (bildet av forrige børsdag fra
# starten av kjøringen, unntaket fra AD-7). Bildene er ikke tatt på nytt, fordi
# endringen ikke endrer noe demosidene viser. Med main-versjonen av fila
# (46b65544) ga hvert avtrykk det som sto her før.
# Rettet 2026-12-23 (story 2.28, gruppens svar kl. 13:20 og 13:35: ECH1, ECH2, BL1–BL3): regnet på
# nytt fordi src/fetch_prices.py, src/lagring_sqlite.py og src/ki_tekst.py er endret. Bildene er ikke
# tatt på nytt, fordi endringene bare gjelder hentingen og utskriften, ikke noe demosidene viser.
# Var 24078f53..., d33303ac..., 3d382473..., 85912107..., dd8d7eda... og 9ef16ab1....
AVTRYKK_BAK_DE_NYE_BILDENE = {
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var feae56da... på 46b65544 og ea2c54e4... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 1257b7bd... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 7690653f... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 2d866f21....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var d0e8e9a8....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var de12dd82....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 1083c816....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var 6bee7e15... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var d8a98b6f....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 00852187....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var 03d04d91....
    "docs/appen/folg-en-aksje-demo.png": "f622a4801e796e6a01c1eaabaa1aa67fbf393c36ab1144f4d98193017553ed9c",
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var d560ab3c... på 2df332d6.
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var 2e810c4c....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var e96958f9....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 3b650cfb....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var c25140bf... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 95c4f601....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var c46e8cad....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var dbc68f28....
    TOPPEN_AV_OVERSIKTEN: "a6113a9824c332a9bb909152e09027ab3bda04677e1660f22dd4abd1b88bf935",
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var cbdc4665... på 46b65544 og 7287f36d... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 9c4a96e4... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var cceb21a5... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var d3d0572e....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var f2a0b9e9....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 4728be3b....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 26fe97ec....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var 78c4f0ab... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 62658e6f....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, med nytt bilde av Børsometeret. Var 8a7a0761....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var 637ecc3f....
    "docs/appen/boersometeret-demo.png": "67575a16a8cacbead3af9aa66da3e8f0d130ed9f4ae8801675ff1af37d4f86cc",
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var f936f273... på 46b65544 og f91bc699... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 2e24dd97... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 3e408ff8... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 123de143....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var 16dc7f2e....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 3fb8a9b1....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 63305105....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var d7ae4d63... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 4aade4bf....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 8773307a....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var 659d572f....
    "docs/appen/min-liste-demo.png": "f46941acf4f4af6cd81720e443065ce91390bef231e5079c4f3a0eb1ca3be831",
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var d560ab3c... på 2df332d6.
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var 2e810c4c....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var e96958f9....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 3b650cfb....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var c25140bf... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 95c4f601....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var c46e8cad....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var dbc68f28....
    "docs/appen/mobil/oversikten-390-demo.png": "a6113a9824c332a9bb909152e09027ab3bda04677e1660f22dd4abd1b88bf935",
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var cbdc4665... på 46b65544 og 7287f36d... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 9c4a96e4... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var cceb21a5... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var d3d0572e....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var f2a0b9e9....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 4728be3b....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 26fe97ec....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var 78c4f0ab... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 62658e6f....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, med nytt bilde av Børsometeret. Var 8a7a0761....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var 637ecc3f....
    "docs/appen/mobil/boersometeret-390-demo.png": "67575a16a8cacbead3af9aa66da3e8f0d130ed9f4ae8801675ff1af37d4f86cc",
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var f936f273... på 46b65544 og f91bc699... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 2e24dd97... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 3e408ff8... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 123de143....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var 16dc7f2e....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 3fb8a9b1....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 63305105....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var d7ae4d63... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 4aade4bf....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 8773307a....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var 659d572f....
    "docs/appen/din-egen-liste-demo.png": "f46941acf4f4af6cd81720e443065ce91390bef231e5079c4f3a0eb1ca3be831",
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 7375a238... på 2df332d6.
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var fb56f843....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 980e287c....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi app.py er endret. Uten nye bilder, fordi endringen ikke vises på investorsiden. Var 24489eeb... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var ff535d1a....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 4127806f....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var 86dc0f6a....
    "docs/appen/investorsiden-brfe-demo.png": "6ab89f8ff93837986ec647c933d422bf51d8afb75298789f93011b69f4a29c1b",
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 7375a238... på 2df332d6.
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var fb56f843....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 980e287c....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi app.py er endret. Uten nye bilder, fordi endringen ikke vises på investorsiden. Var 24489eeb... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var ff535d1a....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 4127806f....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var 86dc0f6a....
    "docs/appen/mobil/investorsiden-brfe-390-demo.png": "6ab89f8ff93837986ec647c933d422bf51d8afb75298789f93011b69f4a29c1b",
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var feae56da... på 46b65544 og ea2c54e4... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 1257b7bd... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 7690653f... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 2d866f21....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var d0e8e9a8....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var de12dd82....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 1083c816....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var 6bee7e15... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var d8a98b6f....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 00852187....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var 03d04d91....
    "docs/appen/mobil/folg-en-aksje-390-demo.png": "f622a4801e796e6a01c1eaabaa1aa67fbf393c36ab1144f4d98193017553ed9c",
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var 7027375e... på 46b65544 og d8a1da95... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 6c1d0db9... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 17b55a3a... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var f4c287b2....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var a0045690....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 62ea4820....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var c885ae3c....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var 8b23f233... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 6929facd....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 34845532....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi aksje.html, stil.css, historikk.py og hjelpetekster.py er endret. Uten nytt bilde, fordi bildet ikke viser «Signalet dag for dag». Var a0062a7d....
    "docs/appen/mobil/notatene-brfe-390-demo.png": "1066f5d0ce16930ffd25105521493e402e3ef5db9357dc14fdbac2c1b7c94096",
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var 7027375e... på 46b65544 og d8a1da95... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 6c1d0db9... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 17b55a3a... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var f4c287b2....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var a0045690....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 62ea4820....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var c885ae3c....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var 8b23f233... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 6929facd....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 34845532....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi aksje.html, stil.css, historikk.py og hjelpetekster.py er endret. Uten nytt bilde, fordi bildet ikke viser «Signalet dag for dag». Var a0062a7d....
    "docs/appen/notatene-brfe-demo.png": "1066f5d0ce16930ffd25105521493e402e3ef5db9357dc14fdbac2c1b7c94096",
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var f936f273... på 46b65544 og f91bc699... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 2e24dd97... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 3e408ff8... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 123de143....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var 16dc7f2e....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 3fb8a9b1....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 63305105....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var d7ae4d63... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 4aade4bf....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 8773307a....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var 659d572f....
    "docs/appen/notatene-min-liste-demo.png": "f46941acf4f4af6cd81720e443065ce91390bef231e5079c4f3a0eb1ca3be831",
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var c3055e94... på 46b65544 og ea9194de... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var a45ef06d... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 9e0d7e35... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 240aeb2c....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var d42a789b....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 162a8ce3....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 6eaed2a0....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var a17a5e9f... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 1d1ea2d5....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 67bf82a5....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var f9edc182....
    "docs/appen/innstillinger-demo.png": "24d770bf9d9cbdac4e202ea4222e18d68e253801cd654c94aa14d8f66a34ebb3",
    # Story 3.3k: de to nye bildene.
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var f936f273... på 46b65544 og f91bc699... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 2e24dd97... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 3e408ff8... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 123de143....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var 16dc7f2e....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 3fb8a9b1....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 63305105....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var d7ae4d63... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 4aade4bf....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 8773307a....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var 659d572f....
    "docs/appen/notatpanelet-demo.png": "f46941acf4f4af6cd81720e443065ce91390bef231e5079c4f3a0eb1ca3be831",
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var f936f273... på 46b65544 og f91bc699... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 2e24dd97... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 3e408ff8... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 123de143....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var 16dc7f2e....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 3fb8a9b1....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var 63305105....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var d7ae4d63... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 4aade4bf....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 8773307a....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var 659d572f....
    "docs/appen/vis-meg-rundt-demo.png": "f46941acf4f4af6cd81720e443065ce91390bef231e5079c4f3a0eb1ca3be831",
    # Story 9.21 (gruppens svar 17.11 kl. 22:18): de to nye bildene.
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var 7027375e... på 46b65544 og d8a1da95... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 6c1d0db9... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 17b55a3a... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var f4c287b2....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var a0045690....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 62ea4820....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var c885ae3c....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var 8b23f233... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var 6929facd....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var 34845532....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:36): bildet er tatt på nytt, med de fire kortene og det lange kortet, og avtrykket er regnet på nytt. Var a0062a7d....
    "docs/appen/signalet-dag-for-dag-demo.png": "1066f5d0ce16930ffd25105521493e402e3ef5db9357dc14fdbac2c1b7c94096",
    # Rettet 2026-12-23 (story 4.5): demo_ki.py (dagens_promptavtrykk for dag-6, og _RETNINGENE etter BL1, gruppens svar kl. 21:36), uten nye bilder, fordi demoteksten for dagen er fra dag-3 og demosidene ikke endres (AK4). Var e54bf06f... på 46b65544 og 7a74658d... før BL1.
    # Rettet 2026-12-24 (story 4.5): regnet på nytt etter rebasen på c8f47ec5 (2.28 del 1, PR #258), fordi demo_ki.py er endret på grenen. Uten nye bilder, som før (AK4). Var 67c5cae3... på c8f47ec5.
    # Rettet 2026-12-26 (story 2.28 del 2, gruppens svar kl. 21:28 og 21:35): regnet på nytt etter rebasen på 2df332d6 (4.5, PR #259), fordi filer bak bildet er endret i del 2 (blant dem app.py, boersdag.py, markedsoversikt.py, hjelpetekster.py, _ramme.html og innstillinger.html) og kvotefil.py er ført i lista. Uten nye bilder, fordi demoen ikke viser kallene og «?»-teksten er skjult (svaret kl. 08:32). Var 111f0e81... på 2df332d6.
    # Rettet 2026-12-27 (story 8.56, gruppens svar kl. 12:15, punktet om BL3 i 4.4): src/templates/aksje.html har setningen om regelforklaringen etter merket ved reserveteksten. Uten nye bilder, fordi demoen ikke har noen reservetekst (test_demobasen_har_ingen_reservetekst). Var 3f94a319....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 14:58): regnet på nytt, fordi filene bak bildet er endret (blant dem app.py, notater.py, lagring_sqlite.py, hjelpetekster.py, stil.css og malene _notat.html, _egne.html, _hjelp.html og index.html). Uten nye bilder; bildene av notatene og Min liste tas i neste bilderunde (issues.md). Var 400a33b2....
    # Rettet 2026-12-28 (story 8.55, gruppens svar kl. 16:48): regnet på nytt, fordi stil.css har «Slett linja» på raden med datoen. Uten nye bilder, som over. Var 5176cfce....
    # Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22 og 19:07): regnet på nytt etter rebasen på 1407fee6 (8.55), fordi markedsoversikt.py (662) og innstillinger.html (C5) er endret. Uten nye bilder, fordi demoen ikke viser kallene. Var eb664457....
    # Rettet 2026-12-28 (story 8.58, gruppens svar kl. 15:17 og 21:03): regnet på nytt etter rebasen på a7cc1ca7 (8.57, PR #265), fordi filer bak bildet er endret (app.py, valg.py og hjelpetekster.py med steg 3 bak «?»). Uten nye bilder, fordi demoen har full liste og ikke viser «Legg til i lista», og «?»-teksten er skjult. Var fbf940ae... på a7cc1ca7.
    # Rettet 2026-12-29 (story 8.59, gruppens svar 28.12 kl. 16:14 og meldingen 29.12 kl. 00:58): regnet på nytt, fordi app.py (ECH5) og stil.css (høyden på «Slett linja» og «Angre», AKF2) er endret. Uten nye bilder; bildene av notatene tas i neste bilderunde (issues.md). Var ad548e4b....
    # Rettet 2026-12-29 (story 8.60, meldingene kl. 22:26 og 22:37): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nye bilder, fordi endringene bare synes på Børsometeret. Var c048d84d....
    # Rettet 2026-12-30 (story 8.61, meldingen kl. 17:00): regnet på nytt, fordi filer bak bildet er endret (blant dem stil.css). Uten nytt bilde, fordi endringen bare synes i «Signalet dag for dag». Var c054ca8d....
    "docs/appen/slett-notatet-demo.png": "fabb23c1380270a295e94581fa8fd9ddfc06a19b50943fc54b7b14d388a4b433",
}
SLIK_TAS_DE_NYE_BILDENE = (
    "Siden bak {bildet} er endret, så bildet viser noe annet enn demoen. Ta det på nytt som "
    "oversikten (SLIK_TAS_BILDET), mot {adresse} med --window-size={bredde},{hoeyde}. Ved 390 px blir "
    "vinduet bredere enn 390 px og bildet kuttes, så ta det av en side på samme port med en iframe som "
    "er 390 px bred og {hoeyde} px høy, src={adresse}, og --virtual-time-budget=8000, så iframen er lastet "
    "(gjennomgangen, BH11). Mål bunnen av siden og endre høyden i DE_NYE_BILDENE hvis den "
    "har flyttet seg. Oppdater så AVTRYKK_BAK_DE_NYE_BILDENE[{bildet!r}] til {avtrykk} i samme commit."
    "{merknad}"
)
# Gjennomgangen av 9.21 (ECH1): bildene som ikke tas som en side fra toppen. Spørsmålet før
# sletting nås bare med en POST, og «Signalet dag for dag» er klippet ut etter id-en.
SLIK_NAAS_BILDET = {
    "docs/appen/slett-notatet-demo.png": (
        " Bildet er ikke toppen av /aksje/BRFE: klikk «Slett» (før 8.37a: «Slett notatet, kjøpet og salget») ved notatet"
        " fra 22.09 på /aksje/BRFE (POST /aksje/BRFE/notat/slett), vent på «Slett notatet?», og ta"
        " hele siden, 1280 × 640."
    ),
    "docs/appen/signalet-dag-for-dag-demo.png": (
        " Bildet er bare delen med id-en signalet-dag-for-dag på /aksje/BRFE?maaned=2026-09, klippet"
        " ut med 16 px over og under, så høyden er delens, ikke bunnen av siden."
    ),
}


def _avtrykk_bak_bildet(filene: tuple[str, ...] = MALENE_BAK_BILDET) -> str:
    """sha256 av stien og innholdet, med LF, for hver fil bak bildet, og av
    merket «Eksempeltall» fra app.py. Story 3.3f: filene er et argument, så
    aksjesiden har sitt eget avtrykk."""
    import hashlib

    import app as app_modul

    filer = list(filene)
    filer += [p.relative_to(ROT).as_posix() for p in (ROT / "src" / "templates").glob("_*.html")]
    filer += [
        p.relative_to(ROT).as_posix()
        for p in (ROT / "src" / "static").rglob("*")
        if p.is_file() and p.suffix.lower() in SKRIFTFILER
    ]
    sum_ = hashlib.sha256()
    for fil in sorted(set(filer)):
        sum_.update(fil.encode("utf-8") + b"\0" + (ROT / fil).read_bytes().replace(b"\r\n", b"\n") + b"\0")
    sum_.update(b"EKSEMPELTALL_MERKE\0" + app_modul.EKSEMPELTALL_MERKE.encode("utf-8"))
    # Story 3.3k (tillegg 1) tok med linja nederst. Story 8.49 (svaret 14.12 kl.
    # 01:50, steg 2) tok den bort fra sidene, og den er ute av avtrykket.
    return sum_.hexdigest()


class TestSkjermbildet:
    """3.3b, punkt b, tilbake i 3.3e: skjermbildet av oversikten i demoen,
    under «Til faglærer», 1280 px bredt, med en alt-tekst som sier at det er
    demoen. Regelen fra 25.09: bildet viser bare demoen. Story 3.3f: i
    docs/appen/ og i knappen «Bilder av appen (demoen)»."""

    def _bildet(self) -> tuple[str, str]:
        # Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): bildet staar paa docs/appen/bilder.md.
        tekst = _bildesiden()
        treff = [(a, s) for a, s in re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", tekst) if s == SKJERMBILDET]
        assert len(treff) == 1, treff
        return treff[0]

    def test_fila_finnes_og_er_1280_px_bred_og_1573_px_hoey(self):
        """Svaret 18.10 kl. 21:42: 1280 x 1573, til bunnen av «Skilte seg ut».
        Ville feilet med bildet fra 3.3b (1280 x 1000), eller et bilde i en
        annen hoeyde enn HOEYDE_PAA_BILDET. Story 8.3: hoeyden er 1630 med
        knapperaden, og navnet paa testen staar, fordi kvalitetssikringen
        viser til det. Story 8.17a: 1690 med periodevalget. Story 8.2b, a:
        1784 med de høyere søylene, 1772 med periodeknappene fra 8.2b, b, 1838 med «Aksjene» fra 8.2b, d, og
        1864 med forklaringen av lys og mørk søyle (svaret 04.11 kl. 09:58).
        Story 8.32: 1939 med linja «Halvfet og strek» i kortet."""
        data = (ROT / SKJERMBILDET).read_bytes()
        assert data[:8] == b"\x89PNG\r\n\x1a\n"
        assert int.from_bytes(data[16:20], "big") == 1280
        assert int.from_bytes(data[20:24], "big") == HOEYDE_PAA_BILDET == 1939

    def test_bildet_har_ingen_tekstfelt(self):
        """Regel 16 (gjennomgangen av 3.3e, BH8 og ECH10): ingen sti eller
        brukernavn i metadataene. Ville feilet med et bilde tatt med et
        verktoey som skriver tEXt, iTXt, zTXt eller eXIf."""
        data = (ROT / SKJERMBILDET).read_bytes()
        i, biter = 8, []
        while i < len(data):
            lengde = int.from_bytes(data[i : i + 4], "big")
            biter.append(data[i + 4 : i + 8].decode("latin-1"))
            i += 12 + lengde
        assert biter[0] == "IHDR" and biter[-1] == "IEND", biter
        assert not {"tEXt", "iTXt", "zTXt", "eXIf"} & set(biter), biter

    def test_teksten_under_bildet_sier_at_det_er_demoen(self):
        """Alt-teksten vises ikke naar bildet lastes (3.3b, BH6)."""
        # Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): bildet staar paa docs/appen/bilder.md.
        tekst = _bildesiden()
        etter = tekst.split(SKJERMBILDET + ")\n", 1)[1].split("\n", 1)[0]
        assert etter == "*Oversikten i demoen, med oppdiktede selskaper og kurser («Eksempeltall»).*"

    def test_bildet_tas_paa_nytt_naar_oversikten_endres(self):
        """Ville feilet hvis en mal, stilarket, en skrift, demodataene eller en
        modul bak oversikten ble endret uten at bildet ble tatt paa nytt.
        Feilmeldingen sier hvordan."""
        avtrykk = _avtrykk_bak_bildet()
        assert avtrykk == AVTRYKK_BAK_BILDET, SLIK_TAS_BILDET.format(avtrykk=avtrykk)

    def test_alt_teksten_sier_at_det_er_demoen(self):
        alt, _ = self._bildet()
        assert "demoen" in alt and "Eksempeltall" in alt and "ikke data fra Oslo Børs" in alt

    def test_bildet_staar_i_knappen_og_ikke_under_til_faglaerer(self):
        """Story 3.3f: bildet står i knappen «Bilder av appen (demoen)» før
        «Innhold», og ikke lenger under «Til faglærer». Ville feilet med
        bildet der det sto før.

        Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): bildet står på bildesiden,
        ikke i README-en, og linja med lenken dit står etter «Til faglærer».
        Ville feilet med bildet igjen i README-en, eller uten linja. Story 9.35:
        «Til faglærer» er tatt ut (00:21 og samlet1 01:23), og «Flere bilder»
        står etter «Innhold», i «Kom i gang»."""
        tekst = README.read_text(encoding="utf-8")
        assert SKJERMBILDET in _knappen_med_bildene()
        assert SKJERMBILDET not in tekst.split("\n## Mappestruktur\n", 1)[0]
        assert "Til faglærer:" not in tekst
        assert tekst.index("**Innhold:**") < tekst.index(f"\n{KOM_I_GANG}\n") < tekst.index(BILDER_AV_APPEN)


class TestAksjesidebildet:
    """Story 3.3f, punkt b: bildet av aksjesiden i demoen, for BRFE fra 25.10
    (gruppens svar 24.10 kl. 23:23, b). Var KVST."""

    def test_fila_er_1280_px_bred_og_like_hoey_som_maalt(self):
        """Ville feilet med et bilde i en annen bredde, eller en annen høyde
        enn den målt til bunnen av grafen."""
        data = (ROT / AKSJESIDEBILDET).read_bytes()
        assert data[:8] == b"\x89PNG\r\n\x1a\n"
        assert int.from_bytes(data[16:20], "big") == 1280
        assert int.from_bytes(data[20:24], "big") == HOEYDE_PAA_AKSJESIDEN

    def test_bildet_har_ingen_tekstfelt(self):
        """Regel 16: ingen sti eller brukernavn i metadataene. Ville feilet
        med tEXt, iTXt, zTXt eller eXIf i fila."""
        data = (ROT / AKSJESIDEBILDET).read_bytes()
        i, biter = 8, []
        while i < len(data):
            lengde = int.from_bytes(data[i : i + 4], "big")
            biter.append(data[i + 4 : i + 8].decode("latin-1"))
            i += 12 + lengde
        assert biter[0] == "IHDR" and biter[-1] == "IEND", biter
        assert not {"tEXt", "iTXt", "zTXt", "eXIf"} & set(biter), biter

    def test_bildet_tas_paa_nytt_naar_aksjesiden_endres(self):
        """Ville feilet hvis malen, en delmal, en skrift, demodataene eller en
        modul bak aksjesiden ble endret uten at bildet ble tatt på nytt.
        Feilmeldingen sier hvordan."""
        avtrykk = _avtrykk_bak_bildet(FILENE_BAK_AKSJESIDEN)
        assert avtrykk == AVTRYKK_BAK_AKSJESIDEN, SLIK_TAS_AKSJESIDEN.format(avtrykk=avtrykk)


VIDEOFILER = {".mp4", ".webm", ".mov"}
# Filer Utforsker og Finder legger i en mappe, som ikke er bilder av appen.
SYSTEMFILER = {"Thumbs.db", ".DS_Store", "desktop.ini"}


# Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): bildene i knappen «Bilder av appen (demoen)» er
# flyttet uendret, med bildetekstene, til en egen side i docs/appen/, med «Tilbake til
# README» øverst og nederst. README-en har linja med lenken dit, med antallet bilder.
BILDESIDEN = ROT / "docs" / "appen" / "bilder.md"
TILBAKE_TIL_README = "[Tilbake til README](../../README.md)"
# Rettet 2026-12-29 (story 8.60, meldingen kl. 22:26): regnet på nytt, fordi teksten under bildet av Børsometeret sier at signalstyrken også står i de små rutene. Var e3069388....
AVTRYKK_AV_BILDENE = "9930c0b249f747af1bb68edec3a84fd5612b1ce1e7d52ed2f4cd9233b3a50d6e"
BILDELINJEN = "Flere bilder: [14 bilder av appen i demoen](docs/appen/bilder.md)."


def _bildesiden() -> str:
    """Siden med bildene, med stiene regnet fra rota, slik de sto i README-en.
    Paa siden staar de regnet fra docs/appen/, saa bare filnavnet staar der."""
    tekst = BILDESIDEN.read_text(encoding="utf-8")
    assert tekst.count(TILBAKE_TIL_README) == 2, "«Tilbake til README» skal staa oeverst og nederst"
    assert "](docs/appen/" not in tekst, "stiene paa siden regnes fra docs/appen/"
    return re.sub(r"\]\(([^)/]+\.png)\)", r"](docs/appen/\1)", tekst)


def _knappen_med_bildene() -> str:
    """Bildene som sto i knappen «Bilder av appen (demoen)». Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59):
    de staar paa docs/appen/bilder.md, mellom innledningen og «Tilbake til
    README» nederst. Navnet paa hjelperen er det gamle, saa testene under
    leser det samme som foer. Story 9.35: siden har to deler til foer «Tilbake
    til README», «Den ekte versjonen» (samlet 1 av 3, `58843c32`) og «Smal skjerm,
    390 px» (instruksjonen kl. 01:21), saa bildene fra knappen er delen foer dem."""
    foer, midten, etter = _bildesiden().split(TILBAKE_TIL_README)
    assert foer.rstrip("\n").endswith("\n# Bilder av appen (demoen)"), foer[-80:]
    assert etter.strip() == "", etter
    midten, skille, resten = midten.partition("\n## Den ekte versjonen\n")
    assert skille and "\n## Smal skjerm, 390 px\n" in resten, "delene etter bildene mangler"
    innledningen, bildene = midten.strip("\n").split("\n\n", 1)
    assert not innledningen.startswith("!["), innledningen
    return "\n" + bildene + "\n\n"


def _bildene(del_: str) -> list[tuple[str, str, str]]:
    """(alt-teksten, stien, teksten under) for hvert bilde i del_."""
    return re.findall(r"^!\[([^\]]*)\]\(([^)]+)\)\n(.*)$", del_, re.MULTILINE)


class TestBildeneAvAppen:
    """Story 3.3f (gruppens svar 18.10 kl. 23:03): bildene av appen står bak
    en knapp rett under beskrivelsen, i docs/appen/, bare av demoen."""

    def test_knappen_staar_rett_under_beskrivelsen_og_er_lukket(self):
        """Ville feilet hvis knappen sto et annet sted, hadde et annet navn,
        eller var åpen som standard (<details open>). Gruppens svar 05.11 kl.
        12:14 og 12:20: toppen av oversikten står synlig mellom beskrivelsen
        og knappen. Ville også feilet uten det bildet, med et annet bilde der,
        eller uten alt-teksten og teksten under.

        Story 9.35: innledningen er gruppens nye tekst (14.12 kl. 12:37 og
        12:50, `8476154b`), og den slutter med setningen om «Ekstra» (12:58,
        `eabf7369`). Rett under står toppen av aksjesiden (12:55, `b487e8b1`)
        med teksten under, og så «Innhold» (01:53). «Til faglærer» er tatt ut
        (00:21 og samlet1 01:23), og «Flere bilder» står i «Kom i gang»."""
        tekst = README.read_text(encoding="utf-8")
        assert "Til faglærer:" not in tekst
        innledningen, etter = tekst.split("\n\n![", 1)
        assert innledningen.endswith("\n\n" + SETNINGEN_OM_EKSTRA), innledningen[-200:]
        toppen, etter = ("![" + etter).split("\n\n", 1)
        alt, sti, under = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)\n(.*)", toppen).groups()
        assert sti == TOPPBILDET and (ROT / sti).is_file(), sti
        assert "i demoen" in alt and "oppdiktede selskaper og kurser" in alt and "ikke data fra Oslo Børs" in alt, alt
        assert under == (
            "*Hva signalet sier: Brattfjell Energi (oppdiktet) fikk 3 av 3 fredag. De tre sjekkene viser hvorfor.*"
        ), under
        assert etter.startswith("**Innhold:** "), etter[:80]
        assert "<summary>Bilder av appen (demoen)</summary>" not in tekst
        assert not [l for l in tekst.splitlines() if l.startswith("**Flere bilder:** ")]
        foer_mappene = tekst.split("\n## Mappestruktur\n", 1)[0]
        assert [l for l in foer_mappene.splitlines() if "](docs/appen/bilder.md" in l] == [BILDER_AV_APPEN]
        assert tekst.index("**Innhold:**") < tekst.index(BILDER_AV_APPEN)
        # Siden med bildene har «Tilbake til README» øverst og nederst.
        siden = BILDESIDEN.read_text(encoding="utf-8")
        assert (
            siden.split("\n---\n", 1)[1].strip("\n").startswith("# Bilder av appen (demoen)\n\n" + TILBAKE_TIL_README)
        )
        assert siden.rstrip("\n").endswith("\n\n" + TILBAKE_TIL_README)
        assert (BILDESIDEN.parent / "../../README.md").resolve() == README.resolve()
        # Lukket som de andre knappene: ingen <details> i README-en er åpen.
        # Story 3.5i: heller ikke i docs/installasjon.md, der pilene står.
        for del_ in (tekst, _installasjonen()):
            assert re.findall(r"<details[^>]*>", del_) == ["<details>"] * del_.count("<details")

    def test_begge_bildene_ligger_i_docs_appen_med_alt_tekst_og_teksten_under(self):
        """Ville feilet hvis et bilde lå utenfor docs/appen/, manglet
        alt-tekst eller teksten under, eller ikke sa at det er demoen med
        oppdiktede tall."""
        knappen = _knappen_med_bildene()
        bilder = _bildene(knappen)
        # Gruppens svar 05.11 kl. 12:14 og 12:20: alle de hele bildene, også de
        # nye av børsometeret og Min liste og ved 390 px. Toppen står over.
        # Story 3.3k (svaret 12.11 kl. 17:09): i rekkefølgen fra knapperaden, og bildene
        # ved 390 px i sin egen knapp. Ville feilet med et bilde i en annen rekkefølge,
        # et bilde for mye eller for lite, eller et bilde ved 390 px her.
        assert [sti for _, sti, _ in bilder] == list(BILDENE_I_KNAPPEN)
        assert set(BILDENE_I_KNAPPEN) | set(BILDENE_PAA_MOBIL) == {
            SKJERMBILDET,
            AKSJESIDEBILDET,
            *(sti for sti in DE_NYE_BILDENE if sti != TOPPEN_AV_OVERSIKTEN),
        }
        for alt, sti, under in bilder:
            assert sti.startswith("docs/appen/") and not sti.startswith(MOBILMAPPA), sti
            assert (ROT / sti).is_file(), sti
            assert "i demoen" in alt and "«Eksempeltall»" in alt and "ikke data fra Oslo Børs" in alt, alt
            assert under.startswith("*") and under.endswith("*"), under
            assert "i demoen" in under and "oppdiktede" in under and "«Eksempeltall»" in under, under
        # Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): bildene, alt-tekstene og tekstene under er
        # flyttet uendret. Avtrykket er av blokka slik den sto i README-en på 001726e0,
        # med stiene regnet fra rota. Endres et bilde eller en tekst, settes det på nytt.
        import hashlib

        assert hashlib.sha256(knappen.strip("\n").encode("utf-8")).hexdigest() == AVTRYKK_AV_BILDENE
        # Ingen andre bilder i knappen, og ingen andre ord enn bildene.
        rest = re.sub(r"^!\[[^\]]*\]\([^)]+\)\n\*[^\n]*\*$", "", knappen, flags=re.MULTILINE)
        assert rest.strip() == "", rest

    def test_bildene_av_appen_staar_bare_i_knappen(self):
        """Ville feilet med et bilde fra docs/appen/ et annet sted i
        README-en, for eksempel under «Til faglærer» som før.

        Story 9.35: bildet øverst er toppen av aksjesiden (12:55, `b487e8b1`),
        linja om 390 px er tatt ut (01:21), og README-en lenker til bildesiden fra
        «Flere bilder» og til delen «Den ekte versjonen» der (samlet 1 av 3,
        `58843c32`). Ville feilet med et bilde til, eller en lenke til et bilde."""
        tekst = README.read_text(encoding="utf-8")
        tekst = tekst.replace(f"]({TOPPBILDET})", "", 1)
        assert MOBILLINJEN not in tekst
        assert tekst.count(BILDER_AV_APPEN) == 1
        uten_knappen = tekst.replace(BILDER_AV_APPEN, "")
        assert "docs/appen/" in uten_knappen.split("\n## Mappestruktur\n", 1)[1]
        assert "](docs/appen/" not in uten_knappen.split("\n## Mappestruktur\n", 1)[0]
        # Story 3.5i: heller ikke i docs/installasjon.md.
        assert "appen/" not in _installasjonen()

    def test_mappa_har_bare_bilder_og_video_av_appen(self):
        """Regel 16: bare bilder og video av demoen. Ville feilet med en annen
        fil i docs/appen/, en undermappe, eller et bilde i mappa som ikke står
        i knappen. Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): og
        siden med bildene, bilder.md, som er den eneste tekstfila der."""
        mappe = ROT / "docs" / "appen"
        # Story 3.3k (svaret 12.11 kl. 17:09): bildene ved 390 px i undermappa mobil/,
        # og ingen andre undermapper. Ville feilet med et bilde ved 390 px utenfor
        # mobil/, et annet bilde i mobil/ eller en mappe til.
        mobil = ROT / MOBILMAPPA
        # Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): siden med bildene, bilder.md, ligger i mappa.
        # Ville feilet med en annen tekstfil der, eller uten siden.
        assert BILDESIDEN.is_file()
        # Bilderunden 14.12 (gruppens svar kl. 15:00 og 19:59): og undermappa ekte/ med
        # bildene av den ekte versjonen, uten tall fra EODHD.
        ekte = ROT / EKTEMAPPA
        filer = [p for p in mappe.rglob("*") if p.name not in SYSTEMFILER and p not in (mobil, ekte, BILDESIDEN)]
        assert mobil.is_dir() and ekte.is_dir()
        assert all(p.is_file() and p.parent in (mappe, mobil, ekte) for p in filer), filer
        i_ekte = sorted(p.relative_to(ROT).as_posix() for p in filer if p.parent == ekte)
        assert i_ekte == sorted(BILDENE_AV_DEN_EKTE), i_ekte
        filer = [p for p in filer if p.parent != ekte]
        assert all(p.suffix.lower() in (BILDEFILER | VIDEOFILER) - {".svg"} for p in filer), filer
        bildene = sorted(p.relative_to(ROT).as_posix() for p in filer if p.suffix.lower() in BILDEFILER)
        # Story 9.35 (gruppens svar 14.12 kl. 12:55, `b487e8b1`): og toppen av aksjesiden.
        assert bildene == sorted([SKJERMBILDET, AKSJESIDEBILDET, *DE_NYE_BILDENE, TOPPBILDET]), bildene
        paa_mobil = sorted(p.relative_to(ROT).as_posix() for p in filer if p.parent == mobil)
        assert paa_mobil == sorted(BILDENE_PAA_MOBIL), paa_mobil
        assert all(DE_NYE_BILDENE[sti][1] == 390 for sti in BILDENE_PAA_MOBIL)
        assert all(v[1] == 1280 for sti, v in DE_NYE_BILDENE.items() if sti not in BILDENE_PAA_MOBIL)

    def test_mobillinja_lenker_til_mappa_med_bildene_ved_390_px(self):
        """Story 3.3k (svaret 12.11 kl. 17:09, spørsmål 2 og 3) la bildene ved 390 px i
        en egen knapp. Story 9.19 (gruppens svar 17.11 kl. 18:26): knappen er tatt bort,
        og én linje lenker til mappa og sier at mobil kanskje kommer senere. Mappa står,
        med de samme bildene, og hvert av dem har sitt bilde ved 1280 px i knappen.

        Story 9.35 (gruppens svar 14.12 kl. 01:21): linja er tatt ut, og bildene står i
        delen «Smal skjerm, 390 px» på bildesiden, i samme rekkefølge, som «Flere bilder»
        lenker til («også på smal skjerm»). Mobil står under «Senere, ikke i v1». Ville
        feilet med linja eller knappen igjen, en lenke til docs/appen/mobil/ i README-en
        utenfor «Mappestruktur», eller uten mappa, delen eller et av bildene."""
        tekst = README.read_text(encoding="utf-8")
        assert MOBILLINJEN not in tekst and MOBILKNAPPEN not in tekst
        foer_mappestrukturen = tekst.split("\n## Mappestruktur\n", 1)[0]
        assert re.findall(r"\]\((docs/appen/mobil/[^)]*)\)", foer_mappestrukturen) == []
        delen = BILDESIDEN.read_text(encoding="utf-8").split("\n## Smal skjerm, 390 px\n", 1)[1]
        assert re.findall(r"\]\((mobil/[^)]+)\)", delen) == [
            sti.removeprefix("docs/appen/") for sti in BILDENE_PAA_MOBIL
        ], delen
        assert (ROT / MOBILMAPPA).is_dir()
        for sti in BILDENE_PAA_MOBIL:
            assert sti.startswith(MOBILMAPPA) and (ROT / sti).is_file(), sti
        # Hvert bilde ved 390 px har et tilsvarende bilde ved 1280 px med samme navn
        # uten «-390» i knappen (gjennomgangen av 3.3k, ECH4).
        tilsvarende = [f"docs/appen/{sti.rsplit('/', 1)[1].replace('-390', '')}" for sti in BILDENE_PAA_MOBIL]
        assert all(s in BILDENE_I_KNAPPEN for s in tilsvarende), tilsvarende
        # Det samme som docs/installasjon.md sier under «Mer for den som vil».
        assert "Appen svarer bare på denne maskinen (127.0.0.1)" in _installasjonen()

    def test_hver_bildelenke_peker_paa_en_fil_som_finnes(self):
        """Story 3.3k: hver lenke til docs/appen/ i README-en, i knappene og i
        «Mappestruktur», peker på en fil eller mappe som finnes, og hvert bilde i mappene
        står i README-en. Ville feilet med en lenke til den gamle plassen for bildene ved
        390 px, eller et bilde i mappa som ingen lenke viser. Story 9.35 (samlet 1 av 3,
        `58843c32`): en lenke kan ha et anker, som delen «Den ekte versjonen» på
        bildesiden, og ankeret finnes i fila."""
        tekst = README.read_text(encoding="utf-8")
        lenker = re.findall(r"\]\((docs/appen/[^)]*)\)", tekst)
        assert lenker, "ingen lenker til docs/appen/"
        for lenke in lenker:
            sti, _, anker = lenke.partition("#")
            assert (ROT / sti).exists(), lenke
            if anker:
                assert anker in _ankrene((ROT / sti).read_text(encoding="utf-8")), lenke
        for sti in DE_NYE_BILDENE:
            assert f"]({sti})" in tekst, sti
        for ny in BILDENE_PAA_MOBIL:
            gammel = "docs/appen/" + ny.rsplit("/", 1)[1]
            assert gammel not in tekst, gammel

    def test_de_nye_bildene_tas_paa_nytt_naar_siden_endres(self):
        """Gruppens svar 05.11 kl. 12:14 og 12:20. Ville feilet hvis en fil bak
        et av de nye bildene ble endret uten at bildet ble tatt på nytt.
        Feilmeldingen sier hvordan."""
        assert set(AVTRYKK_BAK_DE_NYE_BILDENE) == set(DE_NYE_BILDENE)
        for bildet, (adresse, bredde, hoeyde, filene) in DE_NYE_BILDENE.items():
            avtrykk = _avtrykk_bak_bildet(filene)
            assert avtrykk == AVTRYKK_BAK_DE_NYE_BILDENE[bildet], SLIK_TAS_DE_NYE_BILDENE.format(
                bildet=bildet,
                adresse=adresse,
                bredde=bredde,
                hoeyde=hoeyde,
                avtrykk=avtrykk,
                merknad=SLIK_NAAS_BILDET.get(bildet, ""),
            )

    def test_de_nye_bildene_har_bredden_og_hoeyden_de_er_tatt_med(self):
        """Ville feilet hvis et bilde ved 390 px var tatt i et bredere vindu
        og kuttet, eller høyden ikke var den i DE_NYE_BILDENE."""
        for bildet, (_, bredde, hoeyde, _) in DE_NYE_BILDENE.items():
            data = (ROT / bildet).read_bytes()
            assert data[:8] == bytes.fromhex("89504e470d0a1a0a"), bildet
            assert (int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")) == (bredde, hoeyde), bildet

    def test_avtrykket_dekker_modulene_appen_og_demoen_importerer(self):
        """Gjennomgangen (BH1, ECH1): lista over filene bak aksjesiden er ført
        for hånd. Ville feilet hvis appen eller demoen fikk en ny modul i src/
        som verken var med eller unntatt med grunn i IKKE_BAK_AKSJESIDEN."""
        import subprocess
        import sys

        skript = (
            "import sys; from pathlib import Path; src = Path('src').resolve(); sys.path.insert(0, str(src)); "
            "import app, demo; "
            "print('\\n'.join(sorted('src/' + Path(m.__file__).resolve().relative_to(src).as_posix() "
            "for m in list(sys.modules.values()) if getattr(m, '__file__', None) "
            "and Path(m.__file__).resolve().is_relative_to(src))))"
        )
        ut = subprocess.run([sys.executable, "-c", skript], cwd=ROT, capture_output=True, text=True, check=True)
        moduler = set(ut.stdout.split())
        assert "src/app.py" in moduler and "src/aksjedetalj.py" in moduler, moduler
        mangler = moduler - set(FILENE_BAK_AKSJESIDEN) - IKKE_BAK_AKSJESIDEN
        assert not mangler, mangler
        assert IKKE_BAK_AKSJESIDEN <= moduler

    def test_hvert_bilde_har_sitt_eget_avtrykk(self):
        """Ville feilet hvis aksjesiden brukte avtrykket for oversikten, så en
        endret mal bak aksjesiden ikke ga rød test."""
        assert _avtrykk_bak_bildet() == AVTRYKK_BAK_BILDET
        assert _avtrykk_bak_bildet(FILENE_BAK_AKSJESIDEN) == AVTRYKK_BAK_AKSJESIDEN
        assert AVTRYKK_BAK_BILDET != AVTRYKK_BAK_AKSJESIDEN
        assert "src/templates/aksje.html" in FILENE_BAK_AKSJESIDEN
        assert "src/templates/index.html" in MALENE_BAK_BILDET


def _python_krav() -> str:
    """Versjonen i requires-python i pyproject.toml, for eksempel «3.13»."""
    import tomllib

    krav = tomllib.loads((README.parent / "pyproject.toml").read_text(encoding="utf-8"))["project"]["requires-python"]
    treff = re.fullmatch(r">=(\d+\.\d+)", krav)
    assert treff, f"requires-python har en form testene ikke kjenner: {krav}"
    return treff.group(1)


class TestBildeneIDocs:
    def test_bare_de_tre_bildene_i_docs_bilder(self):
        """Gruppen 16.10 kl. 21:38: skjermbildet av oversikten er tatt ut, så
        ingen bilder med ekte data blir liggende. Story 3.3c: under
        docs/bilder/ ligger bare de tre skjermbildene i «Kom i gang», i
        docs/bilder/readme/. Story 3.3e: og bildet av oversikten i demoen.
        Ville feilet med et bilde til, eller et av de fire et annet sted.
        Story 3.3f: bildet av oversikten ligger i docs/appen/, så her er det
        de tre."""
        mappe = README.parent / "docs" / "bilder"
        # Bare bildefiler: Thumbs.db og .DS_Store fra Utforsker og Finder
        # skal ikke felle testen hos sensor (gjennomgangen av 3.3b, BH4, ECH).
        filer = sorted(
            p.relative_to(README.parent).as_posix()
            for p in mappe.rglob("*")
            if p.is_file() and p.suffix.lower() in BILDEFILER
        )
        # Story 3.3e: og bildet av oversikten i demoen. Story 3.3f: det ligger
        # i docs/appen/.
        ventet = [f"docs/bilder/readme/{navn}" for navn in BILDENE.values()]
        # Story 3.4 (godkjent 24.10 kl. 13:43): tegningene til investorsidene
        # i demoen, oppdiktede selskaper uten kurser.
        ventet += [f"docs/bilder/investorsider/svg/{navn}.svg" for navn in INVESTORSIDENE]
        ventet += [f"docs/bilder/investorsider/forhandsvisning/{navn}.png" for navn in INVESTORSIDENE]
        assert filer == sorted(ventet), filer


def _proevetabellen(proeve: str | None = None) -> str:
    """Radene i tabellene i §9, uten linjene under dem. Den daterte linja
    nevner kommandoer som ikke lenger er rader (gjennomgangen av PR 3, VG).
    Med proeve: bare tabellen under «### proeve» (Proeve 2 kom 13.10)."""
    kvalitet = (ROT / "docs" / "kvalitetssikring.md").read_text(encoding="utf-8")
    seksjon = kvalitet.split("## 9. README-prøven", 1)[1].split("\n## ", 1)[0]
    if proeve is not None:
        seksjon = seksjon.split(f"\n### {proeve}\n", 1)[1].split("\n### ", 1)[0]
    return "\n".join(l for l in seksjon.splitlines() if l.startswith("|"))


# Story 3.3h (gruppens svar 20.10 kl. 10:14-10:19): etter de felles stegene
# kommer linja «Velg vei», og demoen og den ekte versjonen staar bak hver sin
# pil, med ankeret i pila.
# Story 3.5f: «Velg vei» heter «Velg versjon», fordi «Velg vei etter hva du
# har» staar under tabellen.
VELG_VEI = "**Velg versjon.**"
# Story 3.5f: dobbeltklikket er en egen del foerst i «Kom i gang», og pila
# til uv har et anker, saa «Velg vei etter hva du har» kan lenke rett inn.
# Gruppens svar 14.12 kl. 14:35: overskriften het «Enklest: dobbeltklikk (anbefalt)» til da.
# Ankeret over den står, så lenkene til det virker som før.
DOBBELTKLIKKET = "Den ekte versjonen (anbefalt)"
# Story 3.5g: overskriften het «Enklest: dobbeltklikk, uten Docker» til 3.5g.
# Ankeret staar paa linja over, saa lenkene til det virker som foer.
DOBBELTKLIKK_ANKER = "enklest-dobbeltklikk-uten-docker"
# Story 3.5h (gruppens svar 29.10 kl. 19:36, a): de 16 lenkene i «Til
# faglærer» foer den ble kortet ned, saa ingen forsvinner.
# Story 3.5i: Docker og demoen staar i docs/installasjon.md.
TIL_FAGLAERER_LENKENE = (
    "#enklest-dobbeltklikk-uten-docker",
    "docs/installasjon.md#med-docker-desktop",
    # Gruppens svar 10.12 kl. 11:40 (spørsmål A): lenken til demoen etter steg 1–4.
    "docs/installasjon.md#demoen",
    "#den-ekte-versjonen",
    "#tester",
    "_bmad-output/planning-artifacts/product-brief.md",
    "_bmad-output/planning-artifacts/tilbakemelding-product-brief.md",
    "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md",
    "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md#kort-fortalt",
    "_bmad-output/planning-artifacts/architecture/architecture-G74-lund-osen-2026-09-22/ARCHITECTURE-SPINE.md",
    "_bmad-output/planning-artifacts/epics.md",
    "docs/brukertest.md",
    "docs/innlevering.md",
    "docs/vurderingsmatrise.md",
    "docs/kvalitetssikring.md",
    "docs/reflection-log.md",
    "docs/ai-prompts/",
    # Story 9.30 (gruppens ønske 03.12): underpunktet «Designen».
    "docs/designen.md",
)
# Story 9.35: lenkene fra «Til faglærer» som ikke står i README-en lenger, og det som står i
# stedet: en annen lenke, et anker («anker:»), eller None når lenken er tatt ut uten erstatning.
LENKENE_ETTER_TIL_FAGLAERER = {
    # «Med Docker Desktop»: «Docker, uv, Linux og hjelp når du står fast: [Installasjonen]»
    # (regel 13-tabellen i spesifikasjonen, rad 3).
    "docs/installasjon.md#med-docker-desktop": "docs/installasjon.md",
    # Ankrene står rett over «Den ekte versjonen (anbefalt)» (svarene 14.12 kl. 14:05–15:10 og
    # 14:35), og «Innhold» lenker til «Kom i gang» (01:53).
    "#enklest-dobbeltklikk-uten-docker": "anker:enklest-dobbeltklikk-uten-docker",
    "#den-ekte-versjonen": "anker:den-ekte-versjonen",
    # Demoen har sin egen overskrift i «Kom i gang» (svarene 14.12 kl. 14:05–15:10, `bcc2f20f`).
    "docs/installasjon.md#demoen": "anker:installasjon-av-demoen-uten-nøkkel",
    # «Dokumentene» lenker til mappa med PRD-en (mockupen 02:00, `ec26817d`).
    "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md": (
        "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/"
    ),
    # Ikke i gruppens mal 02:00 (`ec26817d`), som går foran tilleggene («målet i én fil»).
    # «Kort fortalt» står i PRD-en, og README-en lenker til mappa.
    "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md#kort-fortalt": None,
}
# Lenketeksten i «Til faglærer» og «Velg vei».
# Gruppens svar 14.12 kl. 14:35: lenketeksten følger den nye overskriften.
DOBBELTKLIKK_LENKE = "Den ekte versjonen"
UV_PIL = '<a name="uten-docker-med-uv"></a>Uten Docker, med uv'
ZIP_LENKEN = "https://github.com/IBE160-2026/G74-lund-osen/archive/refs/heads/main.zip"
PILENE = {"Demoen": "demoen", "Den ekte versjonen": "den-ekte-versjonen"}


def _pil(navn: str) -> str:
    """Innholdet i pila for demoen eller den ekte versjonen. Story 3.5i: i
    docs/installasjon.md."""
    treff = re.search(
        rf'^<details>\n<summary><a name="{PILENE[navn]}"></a>{re.escape(navn)}: [^\n]*</summary>\n\n'
        r"(.*?)\n\n</details>$",
        _installasjonen(),
        re.MULTILINE | re.DOTALL,
    )
    assert treff, navn
    return treff.group(1)


def _pilene(tekst: str) -> list[tuple[str, str]]:
    """Pilene paa oeverste nivaa i teksten som (summary uten anker, innhold),
    i rekkefoelgen de staar. Story 3.5g: «Står du fast?» har pilene til
    spoersmaalene inni, saa </details> telles mot <details>, og en pil inni
    en annen hoerer til innholdet."""
    pilene, dybde, start, summary = [], 0, 0, ""
    linjer = tekst.split("\n")
    for i, linje in enumerate(linjer):
        if linje == "<details>":
            if dybde == 0:
                start = i
                # Gjennomgangen av 3.5g (ECH10): en melding, ikke IndexError.
                assert i + 1 < len(linjer), "<details> er siste linje"
                treff = re.fullmatch(r"<summary>(.+)</summary>", linjer[i + 1])
                assert treff, linjer[i + 1]
                summary = re.sub(ANKER_I_PIL, "", treff.group(1))
            dybde += 1
        elif linje == "</details>":
            dybde -= 1
            assert dybde >= 0, i
            if dybde == 0:
                innhold = "\n".join(linjer[start + 2 : i])
                assert innhold.startswith("\n") and innhold.endswith("\n"), summary
                pilene.append((summary, innhold[1:-1]))
    assert dybde == 0
    # Gjennomgangen av 3.5g (ECH11): to piler med samme navn ville gjort at
    # _seksjon leste feil pil.
    navnene = [s for s, _ in pilene]
    assert len(navnene) == len(set(navnene)), navnene
    return pilene


# Story 3.5h (gruppens svar 29.10 kl. 19:36, b, BH7): pila under stegene het
# «Demoen og den ekte versjonen», som tabellen oeverst. Tabellen beholder
# navnet. Innholdet i pila er uendret, saa avtrykket under er det samme.
VELG_VEI_PIL = "Velg vei: dobbeltklikk, Docker eller uv"

# Story 3.5g (gruppens svar 26.10 kl. 23:00): alt i «Kom i gang» utenom de fem
# stegene og de to linjene under staar bak disse pilene, i denne rekkefoelgen.
# Pilene til demoen og den ekte versjonen staar rett etter Docker, med
# advarselen mot down -v under, og ikke inni pila til Docker, saa ankrene i
# <summary> synes (spesifikasjonen 3.5g).
PILENE_I_KOM_I_GANG = (
    VELG_VEI_PIL,
    "Du trenger",
    "Med Docker Desktop",
    # Story 9.35 (gruppens svar 14.12 kl. 13:50 og 13:55, `f092764c`): anbefalingen gjelder den
    # ekte versjonen, så pila til demoen heter «Demoen: uten nøkkel». Var «Demoen: anbefalt for
    # faglærer og sensor, uten nøkkel».
    "Demoen: uten nøkkel",
    "Den ekte versjonen: kurser fra EODHD, med egen nøkkel",
    "Uten Docker, med uv",
    "Slik virker dobbeltklikket",
    "Står du fast?",
)


# Gruppens svar 28.10 kl. 11:19 og 11:23 (e): tabellen «Demoen og den ekte
# versjonen» staar uten pil under «Innhold», foer «Til faglærer».
TABELLEN = '<a name="demoen-og-den-ekte-versjonen"></a>\n\n**Demoen og den ekte versjonen:**\n\n'


# Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): tabellen staar bak en knapp rett under
# ankeret og linja «Demoen og den ekte versjonen:», som staar synlig som foer.
# Story 9.32 (gruppens svar 04.12 kl. 18:42–18:48): tre rader, Kurser, Trenger og KI-tekst, står synlige i en
# tabell rett under linja, og de sju andre bak knappen «Vis alle forskjellene», i en
# tabell med samme hode. Svaret 03.12 kl. 21:57 og 21:59, hele tabellen bak knappen
# «Vis tabellen med forskjellene», er erstattet for de tre radene og navnet på knappen.
# Story 9.35 (svarene 14.12 kl. 14:05–15:10, `bcc2f20f`): den ekte versjonen i første kolonne.
TABELLHODET = "| | Den ekte versjonen | Demoen |\n|---|---|---|\n"
TABELLKNAPPEN = "<details>\n<summary>Vis alle forskjellene</summary>\n\n"
SYNLIGE_RADER = ("Kurser", "Trenger", "KI-tekst")


def _tabellen() -> str:
    """Tabellen med forskjellene mellom de to versjonene i README-en, med
    hodet. Story 9.35 (svarene 14.12 kl. 14:05–15:10, `bcc2f20f`): én tabell
    under overskriften «Forskjellen på den ekte versjonen og demoen» i «Kom i
    gang», med den ekte versjonen i første kolonne, uten knappen og uten linja
    «Demoen og den ekte versjonen:» over. Het før de synlige radene og radene
    bak knappen «Vis alle forskjellene» (story 9.32)."""
    tekst = README.read_text(encoding="utf-8")
    skille = f"\n{TABELLOVERSKRIFTEN}\n\n"
    assert tekst.count(skille) == 1, "tabellen mangler eller staar to ganger"
    tabellen = tekst.split(skille, 1)[1].split("\n\n", 1)[0] + "\n"
    assert tabellen.startswith(TABELLHODET), tabellen[:80]
    return tabellen


def _seksjon(navn: str) -> str:
    """Delen under «### navn» i «Kom i gang», til neste ### eller «Velg vei».
    Fra 3.3h er demoen og den ekte versjonen innholdet i pila. Fra 3.5g er
    resten av «Kom i gang» innholdet i hver sin pil, og dobbeltklikket er
    delen under overskriften til den foerste pila."""
    if navn in PILENE:
        return _pil(navn)
    # Story 3.5i: pilene og «Mer for den som vil» staar i docs/installasjon.md,
    # og dobbeltklikket i README-en.
    pilene = dict(_pilene(_installasjonen()))
    if navn in pilene:
        return pilene[navn].split(f"\n{VELG_VEI}", 1)[0]
    # Gjennomgangen (ECH3): en melding, ikke IndexError, når overskriften mangler.
    kilde = _kom_i_gang() if navn == DOBBELTKLIKKET else _installasjonen()
    assert f"### {navn}\n" in kilde, f"«{navn}» mangler"
    return kilde.split(f"### {navn}\n", 1)[1].split("\n### ", 1)[0]


SEKSJONENE = {"Med Docker Desktop": [1, 2, 3, 4], "Den ekte versjonen": [5, 6, 7, 8, 9], "Demoen": [5, 6, 7]}


# Story 3.3c (svar 2 18.10 kl. 14:48): avsnittet som forklarer hvordan en
# kommando kopieres, staar én gang, sist i «Felles for begge», og hoerer ikke
# til steg 4.
KOPIERINGEN = "**Slik limer du inn en kommando.**"


def _steg(seksjon: str, nummer: int) -> str:
    """Steg nummer i seksjonen, med boksene som hoerer til det."""
    deler = re.split(r"^(\d+)\. ", _seksjon(seksjon).split(f"\n{KOPIERINGEN}", 1)[0], flags=re.MULTILINE)
    return dict(zip(deler[1::2], deler[2::2]))[str(nummer)]


def _detaljer(tekst: str) -> dict[str, str]:
    """Hver <details> i teksten som {summary: svar}. Tomme linjer rundt svaret
    kreves, ellers viser ikke GitHub markdown i det."""
    return dict(re.findall(r"<details>\n<summary>(.+?)</summary>\n\n(.*?)\n\n</details>", tekst, re.DOTALL))


# Story 3.3g: setningen om regelen kl. 14:48 (svaret 19.10 under
# «Prioritering» i epics.md), rett under listene i «Status».
# Story 3.6 (gjennomgangen, ECH5 og BH7): med lista «Ekstra, ferdig» sier
# setningen hvilken «Ekstra» den gjelder. Var «under «Ekstra»,».
# Story 8.25 (gruppens svar 11.11 kl. 16:26): lista «Ekstra, hvis tiden
# rekker» står borte, så setningen sier «Ekstra» igjen, som før 3.6. Ville
# feilet hvis setningen fortsatt viste til en liste som ikke står.
REGELEN_FOR_EKSTRA = (
    "Det som står under «Ekstra», er ikke lovet i briefen og kommer bare med hvis det er ferdig og testet "
    "før README-prøven, senest én uke før innleveringen."
)


def _statuslister(status: str) -> dict[str, list[str]]:
    """Listene i «Status» som {navn: punkter}, story 3.3d. Story 9.35 (instruksjonen
    14.12 kl. 00:24 og mockupen 02:00, `ec26817d`): hver liste står under sin egen
    overskrift «### navn», ikke bak en knapp, med en tom linje og så linjer som
    begynner med «- », til neste tomme linje. Et punkt over flere linjer, eller noe
    annet enn punkter mellom overskriften og den tomme linja, faar testen til aa
    feile."""
    lister = {}
    for navn, kropp in re.findall(r"^### ([^\n]+)\n\n((?:.+\n)+)", status + "\n", re.MULTILINE):
        linjer = kropp.rstrip("\n").split("\n")
        assert all(l.startswith("- ") for l in linjer), (navn, linjer)
        lister[navn] = [l[2:] for l in linjer]
    return lister


def _faq() -> str:
    return _seksjon("Står du fast?")


def _anker(overskrift: str) -> str:
    """Ankeret GitHub lager av en overskrift: smaa bokstaver, mellomrom blir
    bindestrek, og tegn som ikke er bokstav, tall, bindestrek eller
    understrek, faller bort."""
    return re.sub(r"[^\w\- ]", "", overskrift.strip().lower()).replace(" ", "-")


def _uten_bokser(tekst: str) -> str:
    return re.sub(r"^```.*?^```$", "", tekst, flags=re.MULTILINE | re.DOTALL)


# Et bilde paa egen linje, og teksten under i kursiv som eget avsnitt, med
# minst én tom linje imellom (gjennomgangen av 3.3c, BH12, ECH6).
BILDE_MED_TEKST = r"^!\[[^\]]*\]\([^)]+\)[ \t]*\n(?:(?:[ \t]*\n)+\*[^*\n][^\n]*\*[ \t]*(?:\n|$))?"


def _uten_bilder(tekst: str) -> str:
    """Teksten uten bildene og teksten under dem, som telles for seg (svar 2
    18.10 kl. 14:48)."""
    return re.sub(BILDE_MED_TEKST, "", tekst, flags=re.MULTILINE)


def _bildetekst(tekst: str, navn: str) -> str:
    """Teksten i kursiv i avsnittet rett under bildet navn, uten stjernene.
    Tom hvis avsnittet under ikke er i kursiv."""
    treff = re.search(
        rf"^!\[[^\]]*\]\([^)]*/{re.escape(navn)}\)[ \t]*\n(?:[ \t]*\n)+\*([^*\n][^\n]*)\*[ \t]*$",
        tekst,
        re.MULTILINE,
    )
    return treff.group(1) if treff else ""


# Story 3.3h: ankeret i en pil, som GitHub beholder med «user-content-» foran.
ANKER_I_PIL = r'<a name="([^"]+)"></a>'


def _alle_ankrene(tekst: str) -> list[str]:
    """Ankrene i den rekkefoelgen de staar, ogsaa de like: overskriftene og,
    fra 3.3h, ankrene i pilene, utenom kode (gjennomgangen av 3.3h, ECH6)."""
    uten = re.sub(r"`[^`\n]*`", "", _uten_bokser(tekst))
    ankrene = []
    for overskrift, navn in re.findall(rf"^#+ (.+)$|{ANKER_I_PIL}", uten, re.MULTILINE):
        ankrene.append(_anker(overskrift) if overskrift else navn)
    return ankrene


def _git_sporet() -> list[str] | None:
    """Filene git sporer, eller None uten git (ZIP-fila)."""
    import shutil
    import subprocess

    if shutil.which("git") is None or not (ROT / ".git").exists():
        return None
    svar = subprocess.run(["git", "-C", str(ROT), "ls-files", "-z"], capture_output=True, text=True)
    assert svar.returncode == 0, svar.stderr
    return [f for f in svar.stdout.split("\0") if f]


def _ankrene(tekst: str) -> set[str]:
    return set(_alle_ankrene(tekst))


# Spoersmaalene i «Står du fast?» foer 22:32 (76b68cb), og punktene under den
# ekte versjonen som ble flyttet til docs/hjelp.md.
TEMAENE = (
    "Må jeg logge inn eller lage konto?",
    "Hvilken Docker Desktop skal jeg velge?",
    "Hva skjer under installasjonen?",
    "Installasjonen ber om administrator.",
    "Docker Desktop sier at virtualisering mangler.",
    "Docker Desktop ber om å oppdatere WSL (Windows).",
    "Det står ikke «Engine running» etter noen minutter.",
    "ZIP-fila ser ut som en vanlig mappe.",
    "Det er to mapper med samme navn.",
    "Jeg finner ikke ZIP-fila på Mac.",
    "Jeg har fått koden fra før.",
    "Mappa finnes fra før.",
    "Hvilket vindu skal jeg åpne?",
    "Ingenting skjer når jeg limer inn.",
    "Hva betyr cd, og hvordan ser jeg at det gikk?",
    "Mappa lar seg ikke dra inn i vinduet.",
    "Stien har mellomrom og fikk ikke anførselstegn.",
    "Terminal spør om tilgang til Nedlastinger (Mac).",
    "Hva skal jeg se etter i vinduet?",
    "«docker» er ikke gjenkjent, eller «command not found: docker».",
    "«Cannot connect to the Docker daemon», «error during connect» eller «dockerDesktopLinuxEngine».",
    "To kommandoer havnet på samme linje.",
    "«no configuration file provided: not found».",
    "«toomanyrequests» fra Docker Hub.",
    "«port is already allocated», «address already in use» eller «ports are not available».",
    "Siden åpnes ikke.",
    "Hva er demoen?",
    "Hvordan starter jeg neste gang?",
    "Hva med nøkkelen?",
    "Når kan jeg hente?",
    "Oversikten er tom.",
    "Hvor ligger dataene?",
    "Kan appen nås fra nettet?",
)


# Story 3.3d: spoersmaalene som ble tatt ut av «Står du fast?», med svaret
# README-en hadde. docs/hjelp.md har minst det samme svaret (punkt b).
UTE_AV_README = {
    "Mappa lar seg ikke dra inn i vinduet.": (
        "PowerShell er trolig åpnet som administrator, og da sperrer Windows dra og slipp. Lukk vinduet "
        "og åpne PowerShell på vanlig måte (steg 3 med Docker)."
    ),
    "Ingenting skjer når jeg limer inn.": (
        "Kommandoene skrives i PowerShell eller Terminal, ikke i Docker Desktop. Docker Desktop skal "
        "bare være åpent, og du skriver ingenting i det. Ledetekst (Command Prompt) på Windows virker "
        "også for demoen, men stegene er skrevet for PowerShell, og den ekte versjonen trenger "
        # Story 3.5i: boksene staar i docs/installasjon.md, og hjelpen sier det.
        "PowerShell.\n\nKopier kommandoen med ikonet til høyre i den grå boksen i installasjonen. Ikonet synes "
        "først når musa er over boksen. Du kan også markere kommandoen og trykke Ctrl+C (Cmd+C på Mac), "
        "eller skrive den inn. Lim den inn i PowerShell-vinduet fra steg 4 med Ctrl+V (Cmd+V på Mac), og "
        "trykk Enter."
    ),
    "«Cannot connect to the Docker daemon», «error during connect» eller «dockerDesktopLinuxEngine».": (
        "Docker Desktop er ikke startet, eller motoren er ikke klar. Start Docker Desktop, vent til det "
        "står «Engine running» (steg 1 med Docker), og prøv kommandoen igjen."
    ),
    # Story 3.2b: porten er 8000, som i docs/hjelp.md. Setningen om AirPlay,
    # som bruker 5000, er tatt ut (gruppens svar 18.10 kl. 18:58). Fra 3.3h
    # står den bare i git, fordi hjelpen er et levende dokument.
    "«port is already allocated», «address already in use» eller «ports are not available».": (
        "Noe annet bruker port 8000. Kjører den andre versjonen, stopper du den først (se «Bytte mellom "
        "demoen og den ekte versjonen» under «Mer for den som vil»)."
    ),
    "Oversikten er tom.": (
        "Uten henting starter appen med tom oversikt og viser kommandoen som henter. Hent kursene med "
        "steg 8 i den ekte versjonen, og last siden på nytt."
    ),
}
# Raadets forslag (instruksjonen 18.10 kl. 17:04), i rekkefoelgen i README-en.
# Gruppens svar 18.10 kl. 17:40: «Engine running» og «Cannot connect to the
# Docker daemon» er ett spoersmaal, fordi grunnen er den samme. Det staar
# ikke i docs/hjelp.md, der de to spoersmaalene staar hver for seg.
SAMMENSLAATT = (
    "«Engine running» kommer ikke, eller det står «Cannot connect to the Docker daemon» eller «error during connect»."
)
# Story 3.3j: ett spoersmaal for begge meldingene etter cd i steg 4.
CD_SPOERSMAALET = (
    "«is not recognized as the name of a cmdlet» eller «Cannot find path … because it does not exist» etter cd."
)
BEHOLDT_I_README = [
    SAMMENSLAATT,
    "ZIP-fila ser ut som en vanlig mappe.",
    # Story 3.3j (gruppens svar 22.10 kl. 17:42): de to svarene om cd er ett.
    CD_SPOERSMAALET,
    # Story 3.3i (U13): lagt inn foran «no configuration file provided».
    "Nettleseren sier at 127.0.0.1 nektet å koble til.",
    "«no configuration file provided: not found».",
]


class TestReadmeForNybegynnere:
    """Story 3.4, PR 3: «Kom i gang» for en som aldri har brukt Docker eller
    et terminalvindu. Formen fra 11.10 kl. 22:32: to versjoner i en tabell,
    felles steg 1-4, den ekte versjonen (anbefalt til 3.3g) og demoen fra steg 5,
    høyst 8 spørsmål, og resten i docs/hjelp.md."""

    def test_ingen_kommentar_paa_kommandolinjene(self):
        """Linjene skal virke ogsaa i Ledetekst, der # ikke er en kommentar.
        Story 3.5i: boksene staar i docs/installasjon.md, og README-en har ingen."""
        assert _blokkene(_installasjonen()) and not _blokkene(_kom_i_gang())
        for _spraak, blokk in _blokkene(_installasjonen()):
            assert "#" not in blokk, blokk

    def test_en_kommando_per_boks(self):
        """En av oss fikk to kommandoer paa samme linje 11.10."""
        assert _blokkene(_installasjonen())
        for _spraak, blokk in _blokkene(_installasjonen()):
            assert len([l for l in blokk.splitlines() if l.strip()]) == 1, blokk

    def test_bare_kommandoer_i_kom_i_gang(self):
        """En blokk med spraak slapp unna testene for # og én kommando. I
        «Kom i gang» er alle blokker kommandoer, og linja fra terminalen
        staar i docs/hjelp.md."""
        assert {spraak for spraak, _ in _blokkene(_installasjonen())} == {""}

    def test_ingen_bokser_testene_ikke_ser(self):
        """GitHub viser ogsaa ~~~ og ``` med innrykk som bokser."""
        for linje in (_kom_i_gang() + _installasjonen()).splitlines():
            assert not re.match(r"^ +```|^ *~~~", linje), linje

    def test_tabellen_nevner_begge_og_hvilken_som_er_anbefalt(self):
        """Kl. 22:21: to versjoner med forskjellen forklart. Story 3.3g
        (svaret 19.10 kl. 14:46): vi anbefaler demoen, ikke den ekte, og
        tabellen merker ingen av dem. Ville feilet hvis tabellen manglet en
        versjon, eller anbefalte den ekte.

        Story 9.35 (gruppens svar 14.12 kl. 13:50 og 13:55, `f092764c`, og
        14:05–15:10, `bcc2f20f`): anbefalingen er snudd. Den ekte versjonen
        anbefales først i installasjonen og i README-en, og står i første kolonne
        i tabellen. Tabellen merker fortsatt ingen av dem. Ville feilet hvis
        tabellen manglet en versjon, merket en av dem, eller installasjonen
        anbefalte demoen igjen."""
        topp = _installasjonen().split('<summary><a name="med-docker-desktop"></a>', 1)[0]
        hode = [l for l in _tabellen().splitlines() if l.startswith("|")][0]
        assert hode == "| | Den ekte versjonen | Demoen |", hode
        assert "anbefal" not in _tabellen().lower()
        assert ANBEFALINGEN_I_INSTALLASJONEN in topp
        assert "Vi anbefaler demoen" not in topp

    def test_stegene_er_nummerert_og_har_hoeyst_65_ord(self):
        """Felles 1-4, så 5-9 i den ekte versjonen og 5-7 i demoen, hvert
        med hoeyst 65 ord utenom boksene og en sjekk paa at det gikk bra.

        Rettet 2026-10-13 (story 8.0e PR 2, svaret kl. 23:50): ordene telles
        slik leseren ser dem, med lenketeksten og uten adressen bak, og
        grensen er 65, ikke 60. Setningen fra docs/hjelp.md i steg 2 gjorde
        steget til 70 ord, 8 av dem i adressen til GitHub.

        Story 3.3c (svar 2 18.10 kl. 14:48): grensen gjelder teksten i
        steget. Bildet og teksten under det telles for seg, i
        test_teksten_under_hvert_bilde."""
        for seksjon, numre in SEKSJONENE.items():
            funnet = [int(n) for n in re.findall(r"^(\d+)\. ", _seksjon(seksjon), re.MULTILINE)]
            assert funnet == numre, (seksjon, funnet)
            for n in numre:
                tekst = re.sub(r"\]\([^)]*\)", "]", _uten_bilder(_uten_bokser(_steg(seksjon, n))))
                assert len(re.findall(r"\w+", tekst)) <= 65, (seksjon, n)
                assert "klar" in tekst.lower() or "Øverst står" in tekst, (seksjon, n)

    def test_steg_4_mappa_ikke_zip_fila(self):
        """Story 3.3c, rettelse a: i gjennomgangen 16.10 ble ZIP-fila dratt
        inn i stedet for mappa. Steg 4 sier mappa fra steg 2 (ikke ZIP-fila),
        og lenker til svaret om .zip til slutt i linja i docs/hjelp.md, som
        sier Esc (svar 2 kl. 14:48: detaljene i docs/hjelp.md når steget
        ellers blir over 65 ord). Ville feilet hvis .zip-sjekken falt bort
        fra steg 4."""
        steg = _steg("Med Docker Desktop", 4)
        assert "dra mappa `G74-lund-osen-main` fra steg 2 (ikke ZIP-fila), der README og compose ligger" in steg
        sporsmaal = "Står det .zip til slutt i linja."
        # Story 3.5i: stien fra docs/installasjon.md.
        assert f"[Står det `.zip` til slutt?](hjelp.md#{_anker(sporsmaal)})" in steg
        steg4 = _hjelp().split("\n## Steg 4: mappa\n", 1)[1].split("\n## ", 1)[0]
        svar = steg4.split(f"### {sporsmaal}\n\n", 1)[1].split("\n\n", 1)[0]
        assert "Dra mappa du pakket ut i steg 2, ikke ZIP-fila." in svar
        assert "Står det `.zip` til slutt i linja" in svar and "trykker du Esc" in svar
        # Gjennomgangen, VG8 og ECH1: Esc tømmer linja i PowerShell, men ikke
        # i Terminal på Mac, der Ctrl+U gjør det.
        assert "trykker du Esc (Windows) eller Ctrl+U (Mac), så linja blir tom" in svar

    def test_svaret_om_mellomrommet_etter_cd(self):
        """Story 3.3c, rettelse b: i gjennomgangen 16.10 ga `cd"C:\\..."`
        feilen «The term 'cdC:\\...' is not recognized as the name of a
        cmdlet». Spoersmaalet staar under «Står du fast?» og i docs/hjelp.md
        under «Steg 4: mappa», med samme svar. Ville feilet hvis svaret om
        mellomrommet falt bort.

        Story 3.3j: svaret er foerste avsnitt i spoersmaalet for begge
        meldingene etter cd."""
        sporsmaal = CD_SPOERSMAALET
        svar = _detaljer(_faq())[sporsmaal].strip().split("\n\n", 1)[0]
        assert svar.startswith("Kommer «is not recognized as the name of a cmdlet»: Det mangler mellomrom etter `cd`.")
        assert "(steg 4 med Docker)" in svar
        steg4 = _hjelp().split("\n## Steg 4: mappa\n", 1)[1].split("\n## ", 1)[0]
        assert re.search(rf"^### {re.escape(sporsmaal)}$", steg4, re.MULTILINE)
        i_hjelp = steg4.split(f"### {sporsmaal}\n\n", 1)[1].split("\n\n", 1)[0]
        assert i_hjelp.startswith(svar.strip())
        # Gjennomgangen, BH6: svaret i README-en sier ogsaa hva 'docker' i
        # meldingen betyr. «docker» er ikke gjenkjent har sitt eget svar, som står.
        assert "Står det `'docker'` i meldingen, er Docker Desktop ikke installert" in svar
        # Story 3.3e (gjennomgangen, ECH8): og 'uv', som står under «Tester».
        assert "Står det `'uv'` i meldingen, er uv ikke installert" in svar and "«Tester»" in svar
        assert "### «docker» er ikke gjenkjent, eller «command not found: docker»." in _hjelp()

    def test_svaret_om_cannot_find_path(self):
        """Story 3.3c, rettelse c: «Cannot find path» hadde ikke noe svar i
        gjennomgangen 16.10. Spoersmaalet staar under «Står du fast?» og i
        docs/hjelp.md under «Steg 4: mappa», med samme svar. Ville feilet
        hvis svaret falt bort, eller ikke sa at mappa skal dras paa nytt.

        Story 3.3j: svaret er andre avsnitt i spoersmaalet for begge
        meldingene etter cd."""
        sporsmaal = CD_SPOERSMAALET
        # Gjennomgangen av 3.3j (ECH3): andre avsnitt paa begge sider.
        svar = _detaljer(_faq())[sporsmaal].strip().split("\n\n")[1]
        assert svar.startswith(
            "Kommer «Cannot find path … because it does not exist»: Mappa ligger ikke der stien sier,"
        )
        assert "flyttet" in svar and "ZIP-fila ble dratt inn" in svar
        assert "dra mappa inn i vinduet på nytt (steg 4 med Docker)" in svar
        steg4 = _hjelp().split("\n## Steg 4: mappa\n", 1)[1].split("\n## ", 1)[0]
        i_hjelp = steg4.split(f"### {sporsmaal}\n\n", 1)[1].split("\n\n")[1]
        assert i_hjelp.startswith(svar.strip())

    def test_kopieringen_forklares_en_gang_og_hvert_steg_sier_hvor(self):
        """Story 3.3c, rettelse d, med svar 2 kl. 14:48: det var uklart hvor
        kommandoen limes inn og hvor kopi-ikonet er. Forklaringen staar én
        gang, rett foer det foerste steget med en kommando, og hvert steg med
        en kommando sier at den limes inn i PowerShell-vinduet fra steg 4.
        «Serving on» betyr bare at appen kjoerer. Ville feilet hvis et steg
        med en boks ikke sa hvor kommandoen limes inn, eller forklaringen
        manglet en av de tre maatene aa kopiere paa.

        Gjennomgangen av 3.3c: avsnittet er kort, hoeyst 65 ord som et steg
        (VG6, ECH2), og sier at ikonet er knappen stegene nevner (BH3,
        ECH12). «Serving on» forklares i stegene der linja staar, ikke i
        avsnittet. Steg 8 bruker et nytt vindu, saa det sier «det nye
        PowerShell-vinduet», ikke «fra steg 4» (BH1). Svaret under «Står du
        fast?» har ogsaa kopieringen (VG7). Story 3.5i: i docs/installasjon.md."""
        del_ = _installasjonen()
        assert del_.count(KOPIERINGEN) == 1
        avsnitt = del_.split(KOPIERINGEN, 1)[1].split("\n\n", 1)[0]
        for innhold in (
            "Kopier kommandoen med ikonet til høyre i den grå boksen.",
            "Ikonet, som stegene kaller knappen, synes først når musa er over boksen.",
            "markere den og trykke Ctrl+C eller Cmd+C",
            "eller skrive den inn.",
            "Lim den inn i PowerShell-vinduet fra steg 4 (Terminal på Mac)",
        ):
            assert innhold in avsnitt, innhold
        assert len(re.findall(r"\w+", KOPIERINGEN + avsnitt)) <= 65
        # Rett foer det foerste steget med en kommando, og etter steg 4.
        foerste_boks = re.search(r"^```", del_, re.MULTILINE).start()
        # Story 3.3h: rett foer «Velg vei» og pilene.
        # Story 3.5g: steg 4 i Docker, ikke steg 4 i dobbeltklikket.
        assert del_.index("\n4. **Skriv `cd`") < del_.index(KOPIERINGEN) < del_.index(f"\n{VELG_VEI}") < foerste_boks
        assert del_[del_.index(KOPIERINGEN) :].split("\n\n", 1)[1].startswith(VELG_VEI)
        # Hvert steg med en boks sier hvor den limes inn.
        for seksjon, numre in SEKSJONENE.items():
            for n in numre:
                steg = _steg(seksjon, n)
                if not _blokkene(steg):
                    continue
                if (seksjon, n) == ("Den ekte versjonen", 8):
                    assert "lim inn denne i det nye PowerShell-vinduet." in steg
                    assert "nye PowerShell-vinduet fra steg 4" not in steg
                else:
                    assert "i PowerShell-vinduet fra steg 4" in steg, (seksjon, n)
        # BH11: demoen slutter i steg 7 og sier hvor den ekte versjonen
        # begynner. Fra 3.3h med lenken til pila.
        assert (
            "Vil du også prøve den ekte versjonen, går du videre til steg 5 i "
            "[den ekte versjonen](#den-ekte-versjonen) og klikker på pila." in _steg("Demoen", 7)
        )
        # VG7: svaret om innlimingen har kopieringen. Fra 3.3d står det bare i
        # docs/hjelp.md, som sjekkes under.
        # Linja i steg 7 og steg 5 i demoen sier hva den betyr.
        assert "som bare betyr at appen kjører" in _steg("Den ekte versjonen", 7)
        assert "Den linja betyr bare at demoen kjører." in _steg("Demoen", 5)
        # Og docs/hjelp.md der svaret staar.
        innliming = _hjelp().split("### Ingenting skjer når jeg limer inn.\n\n", 1)[1].split("\n### ", 1)[0]
        assert "ikonet til høyre i den grå boksen" in innliming and "Ctrl+C" in innliming
        assert "skrive den inn" in innliming and "PowerShell-vinduet fra steg 4" in innliming
        vinduet = _hjelp().split("### Hva skal jeg se etter i vinduet?\n\n", 1)[1].split("\n### ", 1)[0]
        assert "«Serving on http://0.0.0.0:8000» betyr bare at appen kjører." in vinduet

    def test_stegene_nevner_powershell_og_terminal(self):
        steg = _steg("Med Docker Desktop", 3)
        assert "PowerShell" in steg and "Terminal" in steg and "ikke ISE" in steg

    def test_zip_fila_maa_pakkes_ut(self):
        steg = _steg("Med Docker Desktop", 2)
        assert "«Download ZIP»" in steg and "«Pakk ut alle»" in steg
        # Story 8.0e PR 2: setningen fra «Jeg har fått koden fra før» i
        # docs/hjelp.md staar ordrett til slutt i steg 2.
        svar = _hjelp().split("### Jeg har fått koden fra før.", 1)[1].strip().split("\n\n", 1)[0]
        assert svar == "Har du fått koden som mappe eller ZIP-fil, pakker du den ut og går til steg 3."
        assert _uten_bilder(steg).strip().endswith(svar)
        assert (
            _uten_bilder(_steg("Med Docker Desktop", 4))
            .strip()
            .endswith("Har mappa et annet navn, drar du den mappa der README og compose ligger.")
        )
        assert "Du må pakke ut" in _detaljer(_faq())["ZIP-fila ser ut som en vanlig mappe."]

    def test_advarselen_mot_down_v_staar_synlig(self):
        """22:32: rett under stoppet i den ekte versjonen, synlig og ikke
        lukket. Fra 3.3h (gruppens svar 20.10 kl. 20:20) står den uendret
        rett under pila til den ekte versjonen, utenfor alle piler, så den
        kommer rett etter steg 9 når pila er åpen, og synes for alle når den
        er lukket. Ville feilet hvis advarselen sto i en pil, ikke kom rett
        etter pila til den ekte versjonen, eller var endret. Story 3.5i: i
        docs/installasjon.md."""
        tekst = _installasjonen()
        advarsel = ADVARSELEN_MOT_DOWN_V.split(".**", 1)[0] + ".**"
        assert tekst.count(advarsel) == 1
        assert advarsel not in _pil("Den ekte versjonen")
        assert ADVARSELEN_MOT_DOWN_V in _utenfor_pilene(tekst)
        assert _pil("Den ekte versjonen").endswith("```\ndocker compose down\n```")
        etter_pila = tekst.split('<a name="den-ekte-versjonen"></a>', 1)[1].split("\n</details>\n\n", 1)[1]
        assert etter_pila.split("\n\n", 1)[0] == ADVARSELEN_MOT_DOWN_V

    def test_staar_du_fast_har_hoeyst_5_spoersmaal(self):
        """22:32: FAQ-en var for lang. Hoeyst 8 spoersmaal, hvert som
        <details> med <summary>, og en lenke til docs/hjelp.md.

        Story 3.3c (svar 1 18.10 kl. 14:48): hoeyst 10, for svarene om
        mellomrommet etter cd og «Cannot find path» fra gjennomgangen 16.10.

        Story 3.3d (beslutningen 16.10 kl. 21:53-21:58, svarene 18.10 kl.
        15:37): hoeyst 5. Hvilke fem er raadets forslag, ikke avgjort 16.10.
        Het test_staar_du_fast_har_hoeyst_8_spoersmaal til 3.3c, og
        test_staar_du_fast_har_hoeyst_10_spoersmaal til 3.3d.

        Story 3.3i (instruksjonen 22.10 kl. 16:06, U13): hoeyst 6, for svaret
        paa at 127.0.0.1 nektet aa koble til. Navnet staar, fordi
        docs/vurderingsmatrise.md og vedlegget i docs/kvalitetssikring.md
        nevner testen.

        Story 3.3j (gruppens svar 22.10 kl. 17:42): hoeyst 5 igjen, som
        avgjort 16.10. De to svarene om cd i steg 4 er ett spoersmaal. Ville
        feilet med et sjette spoersmaal (M1)."""
        faq = _faq()
        sporsmaal = _detaljer(faq)
        assert 1 <= len(sporsmaal) <= 5
        assert list(sporsmaal) == BEHOLDT_I_README, list(sporsmaal)
        assert faq.count("<details>") == faq.count("</details>") == faq.count("<summary>") == len(sporsmaal)
        rest = re.sub(r"<details>.*?</details>", "", faq, flags=re.DOTALL)
        assert [l for l in rest.splitlines() if l.strip()] == [
            "Klikk på spørsmålet som passer.",
            # Story 3.5i: stien fra docs/installasjon.md, lenketeksten uendret.
            "Flere spørsmål og svar står i [docs/hjelp.md](hjelp.md).",
        ]

    def test_hvert_tema_staar_i_readme_eller_hjelp(self):
        """Ingenting falt bort da FAQ-en ble kortere: hvert spoersmaal fra
        «Står du fast?» og hvert punkt under den ekte versjonen foer 22:32
        staar som spoersmaal i README-en eller som overskrift i docs/hjelp.md."""
        i_readme = set(_detaljer(_faq()))
        i_hjelp = set(re.findall(r"^### (.+)$", _hjelp(), re.MULTILINE))
        for tema in TEMAENE:
            assert tema in i_readme or tema in i_hjelp, tema

    def test_lenkene_virker(self):
        """Lenker til en fil eller et avsnitt, i README-en og docs/hjelp.md.
        Story 3.5i: og i docs/installasjon.md."""
        readme = README.read_text(encoding="utf-8")
        installasjonen = INSTALLASJONEN.read_text(encoding="utf-8")
        for tekst, mappe, egne in (
            (readme, ROT, _ankrene(readme)),
            (_hjelp(), HJELP.parent, _ankrene(_hjelp())),
            (installasjonen, INSTALLASJONEN.parent, _ankrene(installasjonen)),
        ):
            for maal in re.findall(r"\]\(([^)\s]+)\)", tekst):
                if maal.startswith(("http://", "https://", "mailto:")):
                    continue
                fil, _, anker = maal.partition("#")
                if fil:
                    assert (mappe / fil).exists(), maal
                if anker:
                    ankre = egne if not fil else _ankrene((mappe / fil).read_text(encoding="utf-8"))
                    assert anker in ankre, maal
        assert "](#står-du-fast)" in installasjonen and "](hjelp.md)" in _faq()

    def test_hjelp_har_frontmatter_og_er_nevnt_i_readme(self):
        """Regel 4 og 19."""
        topp = _hjelp().split("---\n", 2)[1]
        for felt in ("title:", "status: aktiv", "created: 2026-10-11", "updated: "):
            assert felt in topp, felt
        readme = README.read_text(encoding="utf-8")
        mappestruktur = readme.split("## Mappestruktur", 1)[1]
        assert "docs/hjelp.md" in mappestruktur
        dokumentene = readme.split("## Dokumentene", 1)[1].split("\n## ", 1)[0]
        assert "](docs/hjelp.md)" in dokumentene

    def test_merket_i_demoen_er_det_samme_som_i_malene(self):
        """Regel 19: 8.0c kan ikke endre merket uten at README-en rettes.
        Fra 8.0c staar merket ett sted, EKSEMPELTALL_MERKE i app.py, med
        «Demoversjon.» foran i malene (tillegget 11.10). Sitatet i README-en
        staar fortsatt ordrett oeverst paa siden."""
        import app as app_modul

        sitert = _steg("Demoen", 6).split("Øverst står «", 1)[1].split("»", 1)[0]
        assert sitert == app_modul.EKSEMPELTALL_MERKE
        # Story 8.0d: merket staar i rammen, som alle tre malene bruker.
        ramme = (ROT / "src" / "templates" / "_ramme.html").read_text(encoding="utf-8")
        # Story 3.3i (U51): lenken til den ekte versjonen i README-en staar
        # etter merket, i samme avsnitt.
        assert re.findall(r'<p class="eksempeltall">(.+?)</p>', ramme) == [
            # Story 8.38 (AK16): «Demoversjon:» står i merket, og «se» er borte.
            "{{ eksempeltall_merke }} Ekte kurser trenger en gratis nøkkel fra EODHD: "
            # Story 8.26: i en ny fane.
            '<a href="{{ ekte_versjonen_url }}" target="_blank" rel="noreferrer">Den ekte versjonen'
            '<span class="pil" aria-hidden="true"> ↗</span><span class="skjult"> (åpnes i en ny fane)</span></a>.'
        ]
        for mal in ("index.html", "aksje.html", "basefeil.html"):
            tekst = (ROT / "src" / "templates" / mal).read_text(encoding="utf-8")
            assert tekst.startswith('{% extends "_ramme.html" %}'), mal

    def test_linja_som_viser_at_appen_er_klar(self):
        """Linja er kopiert fra en kjoering 11.10. Ville feilet hvis porten i
        Dockerfile ble endret, eller app eller demo fikk egen command."""
        kommando = dict(_instruksjoner())["CMD"]
        lytter = re.search(r"--listen=([\d.]+:\d+)", kommando).group(1)
        for tjeneste in ("app", "demo"):
            felt = _tjenester()[tjeneste]
            assert "command" not in felt and "entrypoint" not in felt, tjeneste
        assert f"`Serving on http://{lytter}`" in _steg("Demoen", 5)
        assert f"`Serving on http://{lytter}`" in _steg("Den ekte versjonen", 7)
        tekst = [b for spraak, b in _blokkene(_hjelp()) if spraak == "text"]
        assert len(tekst) == 1
        assert tekst[0].strip() == f"demo-1  | INFO:waitress:Serving on http://{lytter}"

    def test_henvisningene_og_proevetabellen(self):
        """Hver «steg N» peker paa et steg som finnes, og §9 har stegene i
        rekkefoelge for begge versjonene (VG i gjennomgangen av PR 3)."""
        tekst = _kom_i_gang() + _installasjonen() + _hjelp()
        for n in re.findall(r"[Ss]teg (\d+)", tekst):
            assert 1 <= int(n) <= 9, n
        # «steg N i demoen» og «steg N i den ekte versjonen» peker paa et steg
        # som finnes i den versjonen (VG).
        for n in re.findall(r"steg (\d+) i demoen", tekst):
            assert int(n) in SEKSJONENE["Demoen"], n
        for n in re.findall(r"steg (\d+) i den ekte versjonen", tekst):
            assert int(n) in SEKSJONENE["Den ekte versjonen"], n
        tabell = _proevetabellen("Prøve 1")
        # Story 3.5f: hovedveien, dobbeltklikket, står først, i en egen tabell
        # med radene D1-D6, og Docker og uv er reserven under. Story 3.5h
        # (gruppens svar 29.10 kl. 19:36, d, BH9): D7 er linja «Linux», med
        # lenkene til Docker og uv.
        linjer = tabell.splitlines()
        assert linjer[0] == "| # | Steg i README-en | Det som skjedde | Tid (min) |", linjer[0]
        assert re.findall(r"^\| (D\d+) \|", tabell, re.MULTILINE) == [f"D{n}" for n in range(1, 8)]
        reserven = "| # | Kommando eller steg i README-en | Det som skjedde | Tid (min) |"
        assert linjer.count(reserven) == 1
        assert tabell.index("| D6 |") < tabell.index("| D7 |") < tabell.index(reserven)
        d7 = tabell.split("| D7 |", 1)[1].split("\n", 1)[0]
        assert "Linja «Linux»" in d7 and "«Med Docker Desktop»" in d7 and "«Uten Docker, med uv»" in d7, d7
        # Story 3.5i: linja staar i docs/installasjon.md. Raden D7 i proeven
        # viser fortsatt til README-en, og staar som aapent punkt i
        # spesifikasjonen 3.5i (gjennomgangen, VG2).
        assert "**Linux:** bruk [Docker](#med-docker-desktop) eller [uv](#uten-docker-med-uv)" in _installasjonen()
        assert "«Download ZIP»" in tabell.split("| D2 |", 1)[0] and "«Start demoen»" in tabell.split("| D4 |", 1)[0]
        tabell = tabell[tabell.index(reserven) :]
        # Story 3.3c: demoen foer den ekte versjonen, som i README-en, og en
        # kolonne for tiden hvert steg tok.
        assert tabell.splitlines()[0] == reserven
        # Gjennomgangen, BH7: byttet begynner med den ekte versjonen, som kjoerte sist.
        bytte = [l for l in tabell.splitlines() if "| Byttet" in l]
        assert len(bytte) == 1
        assert bytte[0].startswith(
            "| 16 | Byttet, fra den ekte versjonen til demoen og tilbake: "
            "`docker compose up --build`, så `docker compose down`"
        ), bytte[0]
        assert tabell.index("| Demoen, steg 7:") < tabell.index("| Den ekte versjonen, steg 5:")
        assert [int(n) for n in re.findall(r"^\| (\d+) \|", tabell, re.MULTILINE)] == list(range(1, 24))
        assert [int(n) for n in re.findall(r"\| Steg (\d+):", tabell)] == [1, 2, 3, 4]
        assert [int(n) for n in re.findall(r"\| Den ekte versjonen, steg (\d+):", tabell)] == [5, 6, 7, 8, 9]
        assert [int(n) for n in re.findall(r"\| Demoen, steg (\d+):", tabell)] == [5, 6, 7]
        # Proeve 2 (13.10) er den ekte versjonen med egen noekkel, steg 5-9.
        tabell = _proevetabellen("Prøve 2: den ekte versjonen med egen nøkkel")
        assert re.findall(r"\| Steg (\d+):|\| Demoen, steg (\d+):", tabell) == []
        assert [int(n) for n in re.findall(r"\| Den ekte versjonen, steg (\d+):", tabell)] == [5, 6, 7, 8, 9]

    def test_stopp_i_begge_versjonene(self):
        assert [b.strip() for _, b in _blokkene(_steg("Den ekte versjonen", 9))] == ["docker compose down"]
        assert [b.strip() for _, b in _blokkene(_steg("Demoen", 7))] == ["docker compose --profile demo down"]
        assert "Ctrl+C" in _steg("Demoen", 7) and "Ctrl+C" in _steg("Den ekte versjonen", 9)

    def test_installasjonen_av_uv_staar_foer_uv_sync(self):
        """Story 3.3e, punkt b (gruppens svar 18.10 kl. 20:39): «Tester» har
        installasjonen av uv foer uv sync, én boks for Windows (PowerShell) og
        én for Mac (Terminal), og hva man gjoer naar uv ikke blir funnet.
        «Uten Docker, med uv» viser dit og har ingen egen kopi, og
        docs/hjelp.md har samme svar. Ville feilet hvis en av boksene manglet,
        sto etter uv sync, eller sto ogsaa i «Uten Docker, med uv».

        Story 9.35 (gruppens svar 14.12 kl. 01:08–01:23, regel 13-tabellen i
        spesifikasjonen): installasjonen av uv er flyttet til «Kjør testene
        selv» i kvalitetssikringen, som «Tester» lenker til. Svaret når uv ikke
        blir funnet, viser til «Står du fast?» i installasjonen, og tiden fra
        08.11 er erstattet av tiden i CI (00:24)."""
        tester = README.read_text(encoding="utf-8").split("\n## Tester\n", 1)[1].split("\n## ", 1)[0]
        assert "](docs/kvalitetssikring.md#kjoer-testene)" in tester
        kjoer = _kjoer_testene()
        assert "](https://docs.astral.sh/uv/getting-started/installation/)" in kjoer
        assert f"Windows (PowerShell):\n\n```\n{UV_WINDOWS}\n```" in kjoer
        assert f"Mac (Terminal):\n\n```\n{UV_MAC}\n```" in kjoer
        assert kjoer.index(UV_WINDOWS) < kjoer.index(UV_MAC) < kjoer.index("`uv sync`")
        assert "«The term 'uv' is not recognized» eller «command not found: uv»" in kjoer
        assert (
            "se [«Står du fast?»](installasjon.md#står-du-fast) i installasjonen: lukk vinduet, åpne et nytt og gå til mappa."
            in kjoer
        )
        assert "Første `uv sync` laster ned Python og pakkene" in kjoer
        assert "mellom 10 og 14 minutter på maskinen vår 08.11, gjelder ikke lenger." in kjoer
        uv = _seksjon("Uten Docker, med uv")
        assert "[«Tester»](../README.md#tester)" in uv
        assert UV_WINDOWS not in uv and UV_MAC not in uv and "install.ps1" not in uv and "install.sh" not in uv
        funnet = "lukker du vinduet, åpner et nytt og går til mappa, som i "
        sporsmaal = "«The term 'uv' is not recognized» eller «command not found: uv»."
        svar = _hjelp().split(f"### {sporsmaal}\n\n", 1)[1].split("\n\n", 1)[0]
        assert funnet in svar and "](../README.md#tester)" in svar
        assert "[kvalitetssikringen](kvalitetssikring.md#kjoer-testene)" in svar

    def test_variablene_i_tabellen_er_de_i_env_example(self):
        """Story 3.3e, punkt c: tabellen under «Variablene i .env» har de
        samme variablene som .env.example, og hver av dem leses i src/.
        Testen leser .env.example, aldri .env. Ville feilet med en variabel i
        .env.example som ikke stod i tabellen, eller en i tabellen som koden
        ikke leser."""
        eksempel = (ROT / ".env.example").read_text(encoding="utf-8")
        # Ogsaa «export NAVN=» og mellomrom foer =, som dotenv godtar (ECH6).
        i_fila = set(re.findall(r"^#?\s*(?:export\s+)?([A-Z][A-Z0-9_]+)\s*=", eksempel, re.MULTILINE))
        knapp = _detaljer(_seksjon("Mer for den som vil"))["Variablene i .env"]
        rader = [l for l in knapp.splitlines() if l.startswith("| `")]
        i_tabellen = [re.match(r"\| `([A-Z0-9_]+)` \|", l).group(1) for l in rader]
        assert len(i_tabellen) == len(set(i_tabellen)) and set(i_tabellen) == i_fila, (i_tabellen, i_fila)
        for rad in rader:
            assert len([c for c in rad.strip("|").split("|")]) == 4, rad
        kilde = "\n".join(p.read_text(encoding="utf-8") for p in sorted((ROT / "src").glob("*.py")))
        for navn in i_tabellen:
            assert f'"{navn}"' in kilde, navn
        assert "`OSE_DEMO` og `OSE_I_DOCKER` settes av `compose.yaml` og `Dockerfile`" in knapp
        # Steg 6 viser dit.
        assert "[`.env`](#mer-for-den-som-vil)" in _steg("Den ekte versjonen", 6)

    def test_standardene_i_tabellen_er_de_i_koden(self):
        """Gjennomgangen av 3.3e (BH2, BH3, VG5): standardene i tabellen er
        de koden, .env.example, compose.yaml og Dockerfile bruker. Ville
        feilet hvis standardadressen til Ollama, adressen i compose,
        OSE_KI_TJENESTE=lokal i .env.example (av til story 3.7, tillegg 1)
        eller lokal uten variabelen ble
        endret uten at tabellen fulgte, eller OSE_DEMO og OSE_I_DOCKER ikke
        ble satt der tabellen sier."""
        from ki_lokal import STANDARD_URL
        from ki_tekst import LOKAL

        knapp = _detaljer(_seksjon("Mer for den som vil"))["Variablene i .env"]
        rader = {re.match(r"\| `([A-Z0-9_]+)` \|", l).group(1): l for l in knapp.splitlines() if l.startswith("| `")}
        assert f"`{STANDARD_URL}`" in rader["OSE_KI_OLLAMA_URL"]
        ollama_i_compose = [l.strip() for l in _tjenester()["hent"]["environment"]]
        assert "OSE_KI_OLLAMA_URL: http://ollama:11434" in ollama_i_compose, ollama_i_compose
        assert "`http://ollama:11434` i Docker" in rader["OSE_KI_OLLAMA_URL"]
        eksempel = (ROT / ".env.example").read_text(encoding="utf-8")
        # Rettet 2026-11-12 (story 3.7, tillegg 1, gruppens svar 12.11 kl. 16:32):
        # her sto av. KI-teksten står på i en ny installasjon.
        assert re.search(rf"^OSE_KI_TJENESTE={LOKAL}$", eksempel, re.MULTILINE)
        assert f"`{LOKAL}` etter steg 6" in rader["OSE_KI_TJENESTE"]
        assert f"gjelder `{LOKAL}`" in rader["OSE_KI_TJENESTE"]
        assert 'OSE_DEMO: "1"' in COMPOSE.read_text(encoding="utf-8")
        assert "OSE_I_DOCKER=1" in (ROT / "Dockerfile").read_text(encoding="utf-8")
        assert "Med uv slås demoen på med `--demo`." in knapp

    def test_mer_for_den_som_vil_er_lukket(self):
        """22:32: Bytte og uv staar, lukket i <details> under én overskrift."""
        mer = _seksjon("Mer for den som vil")
        # Story 10.2: den lokale modellen, ogsaa lukket. Story 3.3e:
        # variablene i .env.
        # Story 3.5f: uv med ankeret, saa «Velg vei» kan lenke rett inn. Fra
        # 3.5g (gruppens svar 26.10 kl. 23:00) staar uv i sin egen pil foer
        # «Slik virker dobbeltklikket», og ikke her.
        assert set(_detaljer(mer)) == {
            "Bytte mellom demoen og den ekte versjonen",
            "Variablene i .env",
            "Den lokale modellen for KI-teksten (valgfri)",
            # Story 10.7: egen noekkel, ogsaa lukket.
            "Egen nøkkel til Gemini, Anthropic eller OpenAI (valgfri)",
            # Story 2.3d: hentingen hver kveld, ogsaa lukket, med ankeret
            # docs/hjelp.md lenker til.
            '<a name="hentingen-hver-kveld"></a>Hentingen hver kveld med Oppgaveplanlegging (Windows, valgfri)',
            # Story 3.5a: start med dobbeltklikk sto her, lukket, til gruppen
            # valgte hovedvei. Fra 3.5f (svaret 25.10 kl. 11:32) er den en
            # egen del foerst i «Kom i gang».
        }
        assert not any("uv" in s for s in _detaljer(mer))

    def test_uv_delen_er_to_nummererte_lister(self):
        """Story 3.3d, punkt c: uv-delen under «Mer for den som vil» er to
        korte nummererte lister, «Demoen» og «Den ekte versjonen», med én
        linje før hver boks. Kommandoene er de samme som før 3.3d. Ville
        feilet hvis en liste manglet, et punkt fikk mer enn én linje, eller
        en kommando ble endret."""
        uv = _seksjon("Uten Docker, med uv")
        forventet = {
            "Demoen": ["uv sync", "uv run python src/demo.py", "uv run python src/app.py --demo"],
            "Den ekte versjonen": [
                "cp .env.example .env",
                "uv run python src/fetch_prices.py",
                "uv run python src/app.py",
            ],
        }
        assert uv.index("**Demoen**\n\n") < uv.index("**Den ekte versjonen**\n\n")
        demo, ekte = uv.split("**Demoen**\n\n", 1)[1].split("**Den ekte versjonen**\n\n", 1)
        ekte, etter = ekte.split("\n\nBasen, demobasen", 1)
        # Gjennomgangen, ECH6: setningene foer og etter listene staar.
        # Story 3.3e: installasjonen av uv står bare under «Tester».
        assert uv.startswith(
            "Med Python 3.13 og [uv](https://docs.astral.sh/uv/). Installasjonen av uv står under "
            "[«Tester»](../README.md#tester). Først demoen.\n\n**Demoen**"
        )
        assert etter.startswith(" og øyeblikksbildene ligger da i `data/` i mappa. Uten `--demo` åpner")
        for navn, liste in (("Demoen", demo), ("Den ekte versjonen", ekte)):
            punkter = re.findall(r"^(\d+)\. ([^\n]+)\n\n```\n([^\n]+)\n```$", liste, re.MULTILINE)
            assert [int(n) for n, _, _ in punkter] == list(range(1, len(forventet[navn]) + 1)), (navn, punkter)
            assert [k for _, _, k in punkter] == forventet[navn], navn
            assert all(linje.endswith(":") for _, linje, _ in punkter), navn
            # Ingenting annet i lista enn punktene og boksene.
            rest = re.sub(r"^\d+\. [^\n]+\n\n```\n[^\n]+\n```$", "", liste, flags=re.MULTILINE)
            assert not rest.strip(), (navn, rest)

    def test_svarene_beholdt_innholdet(self):
        """Gjennomgangen 11.10 (VG): bare overskriftene ble sjekket etter
        flyttingen. Innholdet fra svarene foer 22:32 staar i README-en eller
        docs/hjelp.md. Ville feilet hvis et svar ble tomt eller mistet en del."""
        tekst = _faq() + _hjelp()
        for innhold in (
            "wsl --update",
            "Quit Docker Desktop",
            "hvalen ved klokka",
            "AMD64",
            "Apple Silicon",
            "Safari",
            "administrator, og da sperrer Windows dra og slipp",
            "`.env` med nøkkelen",
            "port 8000",
            "Ledetekst",
            "Ikke velg «Windows PowerShell ISE»",
            "filene README og compose",
            "uten filendelsen",
            "virtualisering",
            "toomanyrequests",
            "samme IP-adresse",
            "Dataene ligger i to Docker-volumer",
            "20 kall i døgnet",
            "notepad .env",
            "open -e .env",
            "nano .env",
            "før midnatt",
            "helgen",
            "Appen kan ikke nås fra nettet",
            "lim inn stoppkommandoen",
            "Cmd+mellomrom",
            "Svar OK",
            "Pakk ut alle",
            "glidelås",
        ):
            assert innhold in tekst, innhold

    def test_spoersmaalene_som_ble_tatt_ut_staar_i_hjelp(self):
        """Story 3.3d, punkt b: hvert spoersmaal som ble tatt ut av «Står du
        fast?», staar i docs/hjelp.md med minst det samme svaret som
        README-en hadde. Ville feilet hvis et av dem ble tatt ut av README-en
        uten aa staa i docs/hjelp.md."""
        i_hjelp = dict(re.findall(r"^### ([^\n]+)\n\n(.*?)(?=\n\n### |\n\n## |\Z)", _hjelp(), re.MULTILINE | re.DOTALL))
        i_readme = _detaljer(_faq())
        for sporsmaal, svar in UTE_AV_README.items():
            assert sporsmaal not in i_readme, sporsmaal
            assert sporsmaal in i_hjelp, sporsmaal
            assert i_hjelp[sporsmaal].strip().startswith(svar), sporsmaal

    def test_det_foerste_spoersmaalet_er_at_docker_ikke_kjoerer(self):
        """Gruppens svar 18.10 kl. 17:40: det første spørsmålet under «Står du
        fast?» er ett spørsmål om at Docker ikke kjører, med begge meldingene
        i overskriften. Svaret har det som sto i begge svarene i
        docs/hjelp.md, som står hver for seg. Ville feilet hvis det første
        spørsmålet ikke nevnte både «Engine running» og «Cannot connect to the
        Docker daemon», eller svaret mistet noe fra et av de to."""
        sporsmaal = list(_detaljer(_faq()))
        assert "«Engine running»" in sporsmaal[0] and "«Cannot connect to the Docker daemon»" in sporsmaal[0]
        assert "«error during connect»" in sporsmaal[0]
        svar = _detaljer(_faq())[sporsmaal[0]]
        i_hjelp = dict(re.findall(r"^### ([^\n]+)\n\n(.*?)(?=\n\n### |\n\n## |\Z)", _hjelp(), re.MULTILINE | re.DOTALL))
        ikke_startet = i_hjelp[
            "«Cannot connect to the Docker daemon», «error during connect» eller «dockerDesktopLinuxEngine»."
        ]
        engine = i_hjelp["Det står ikke «Engine running» etter noen minutter."]
        assert svar.startswith(ikke_startet.strip())
        # «Avslutt Docker Desktop helt:» er blitt «avslutter du Docker Desktop
        # helt:» i samme setning. Resten står ordrett.
        assert engine.startswith("Avslutt Docker Desktop helt: ")
        assert "avslutter du Docker Desktop helt: " + engine.split("helt: ", 1)[1].strip() in svar

    def test_like_spoersmaal_har_samme_svar(self):
        """Et spoersmaal som staar baade i README-en og i docs/hjelp.md, har
        samme svar begge steder. Svaret i docs/hjelp.md kan ha mer etter."""
        i_hjelp = dict(re.findall(r"^### ([^\n]+)\n\n(.*?)(?=\n\n### |\n\n## |\Z)", _hjelp(), re.MULTILINE | re.DOTALL))
        # Mutanten H13 overlevde foerst: (.+) med DOTALL slukte resten av fila,
        # saa bare ett spoersmaal ble lest, og ingen ble sammenlignet.
        assert len(i_hjelp) == len(re.findall(r"^### ", _hjelp(), re.MULTILINE))
        felles = [s for s in _detaljer(_faq()) if s in i_hjelp]
        # Story 3.3d: alle i README-en står også i docs/hjelp.md, utenom det
        # sammenslåtte spørsmålet (svaret kl. 17:40), som har sin egen test.
        assert len(felles) == len(_detaljer(_faq())) - 1 and SAMMENSLAATT not in felles, felles
        for sporsmaal, svar in _detaljer(_faq()).items():
            if sporsmaal in i_hjelp:
                assert i_hjelp[sporsmaal].strip().startswith(svar.strip()), sporsmaal

    def test_boksene_i_hjelp_foelger_de_samme_reglene(self):
        """Gjennomgangen 11.10 (VG): docs/hjelp.md har ogsaa kommandoer.
        Ingen #, én kommando per boks, bare blokker uten spraak eller text, og
        ingen ~~~ eller ``` med innrykk."""
        hjelp = _hjelp()
        for spraak, blokk in _blokkene(hjelp):
            assert spraak in ("", "text"), spraak
            if not spraak:
                assert "#" not in blokk and len([l for l in blokk.splitlines() if l.strip()]) == 1, blokk
        for linje in hjelp.splitlines():
            assert not re.match(r"^ +```|^ *~~~", linje), linje

    def test_til_faglaerer_og_kom_i_gang_foer_status(self):
        """Kl. 23:41: beskrivelsen, så «Til faglærer», så «Kom i gang»,
        så «Status». Ville feilet hvis «Status» kom foerst igjen, eller noe
        kom mellom beskrivelsen og «Til faglærer», utenom bildene, «Innhold»
        og tabellen «Demoen og den ekte versjonen» (svarene 28.10 kl. 11:19
        og 11:23, e).

        Story 9.35: «Til faglærer» er tatt ut (00:21 og samlet1 01:23), og
        tabellen står i «Kom i gang» (svarene 14.12 kl. 14:05–15:10,
        `bcc2f20f`). Over «Kom i gang» står innledningen (12:37, 12:50 og
        12:58), bildet av toppen av aksjesiden med teksten under (12:55) og
        «Innhold» (01:53), og ingen knapp. Ville feilet hvis «Status» kom før
        «Kom i gang», eller noe annet sto mellom innledningen og «Kom i gang»."""
        tekst = README.read_text(encoding="utf-8")
        kom_i_gang = f'\n<a name="kom-i-gang"></a>\n\n{KOM_I_GANG}\n'
        for del_ in (kom_i_gang, "\n## Status\n", "\n## Tester\n"):
            assert del_ in tekst, del_
        assert "Til faglærer:" not in tekst
        assert tekst.index(kom_i_gang) < tekst.index("\n## Status\n") < tekst.index("\n## Tester\n")
        topp = tekst.split(kom_i_gang, 1)[0]
        assert "<details>" not in topp and "\n## " not in topp
        avsnitt = [a.strip() for a in topp.split("\n\n") if a.strip()]
        assert avsnitt[-1] == "---", avsnitt[-1]
        assert avsnitt[-2].startswith("**Innhold:** "), avsnitt[-2]
        assert avsnitt[-3].startswith("![Toppen av aksjesiden i demoen") and f"]({TOPPBILDET})\n*" in avsnitt[-3]
        assert avsnitt[-4] == SETNINGEN_OM_EKSTRA, avsnitt[-4]
        assert avsnitt[-5].startswith("Appen viser "), avsnitt[-5]
        assert avsnitt[-9].startswith("OSE Signal er utviklet for vanlige sparere"), avsnitt[-9]
        assert avsnitt[-10].startswith("Gruppe G74 (Ai Ai Ai)"), avsnitt[-10]
        assert SKJERMBILDET not in topp

    def test_status_uten_storynumre_og_uten_kommando(self):
        """Kl. 23:41: «Status» i vanlige ord, uten storynumre og uten
        kommandoen, som sto uten stegene foer den. Datoer som «13.–16.10» er
        lov, storynumre i alle formene vi har brukt er ikke det.

        Story 9.35 (instruksjonen 14.12 kl. 00:24 og mockupen 02:00, `ec26817d`):
        listene står under overskriftene «Ferdig», «Ekstra, ferdig» og «Senere,
        ikke i v1», ikke bak knapper. «Neste i v1», «README-prøven står igjen» og
        setningen om regelen for «Ekstra» er tatt ut, og Børsmeldinger står under
        «Senere, ikke i v1» (regel 13-tabellen i spesifikasjonen). Punktene i
        «Ferdig» er skrevet om etter mockupen og er låst ordrett i
        tests/test_readme_runden_9_32.py, så sakene under er ordene som står der.
        Linja øverst er låst ordrett i samme fil, med prøven 14.12 (svaret kl. 18:35)."""
        tekst = README.read_text(encoding="utf-8")
        assert "\n## Status\n" in tekst
        status = tekst.split("\n## Status\n", 1)[1].split("\n## ", 1)[0]
        assert not re.search(r"\(\s*\d{1,2}[AB]?\.\d", status), status
        assert not re.search(r"\b\d{1,2}[AB]?\.\d{1,2}[a-z]\b", status), status
        assert not re.search(r"\b\d{1,2}-\d{1,2}[a-z]?\b", status), status
        assert not re.search(r"\b[Ss]tor(y|ies|yen)\b|PR #\d", status), status
        assert "```" not in status and "~~~" not in status and "`" not in status
        assert not re.search(r"docker[ -]compose|uv run", status, re.IGNORECASE)
        # Gruppens svar 15.12 kl. 10:19 (steg 1 b): ny ordlyd uten «Versjon 1 er ferdig».
        assert re.match(r"\n\d+ punkter er ferdige, i tillegg til \d+ ekstra\. README-prøvene ", status)
        assert "under utvikling" not in status and "<details>" not in status
        for innhold in (
            "hentingen",
            "Docker",
            "demoen",
            "README-en",
            "kallene som er igjen",
            "hjelp bak «?»",
            "tydeligere merking",
            "utseendet fra designforslaget",
            "KI-teksten",
            "Euronext",
            "fra en lokal modell",
            "bare tekster som besto kontrollen",
            "](_bmad-output/implementation-artifacts/sprint-status.yaml)",
        ):
            assert innhold.lower() in status.lower(), innhold
        assert "Flettet til main" not in status.split("«Ferdig» betyr flettet til main.", 1)[0]
        lister = _statuslister(status)
        assert list(lister) == ["Ferdig", "Ekstra, ferdig", "Senere, ikke i v1"], list(lister)
        for navn, punkter in lister.items():
            # Rettet 2026-12-30 (gruppens svar kl. 20:00): «Ekstra, ferdig» har 9 punkter. De andre høyst 8.
            assert 1 <= len(punkter) <= (9 if navn == "Ekstra, ferdig" else 8), (navn, len(punkter))
        # Story 9.35: grensen på 20 ord per punkt gjelder ikke punktene fra mockupen 02:00
        # (`ec26817d`), som er gruppens tekst og låst ordrett i tests/test_readme_runden_9_32.py.
        assert len(lister["Ferdig"]) == 8, lister["Ferdig"]
        ferdig = "\n".join(lister["Ferdig"]).lower()
        for sak in (
            "hentingen",
            "kallene som er igjen",
            "docker for begge versjonene",
            "demoen",
            "hjelp bak «?»",
            "tydeligere merking",
            "datoene",
            "lenken til investorsiden",
            "signalet dag for dag",
            "oversikten og utseendet fra designforslaget",
            "sortering ved klikk i kolonneraden",
            "ki-teksten forklarer sjekkene og mønstrene",
            "fra en lokal modell eller egen nøkkel",
            "hver børsdag, også fra 2027",
            "utseendet fra designforslaget og skissene 06.11",
            "bare tekster som besto kontrollen",
            "med bryter",
            "med børsdagskontroll",
            "kursene og hovedindeksen",
            "hovedindeksen over tabellen",
            "søylene",
            "stiplet linje i kursgrafen",
            "fra kl. 22",
            "alle 10 fargekombinasjonene av de tre sjekkene, ki-tekst fra gemma og investorsider",
            "periodevalget",
            "min liste med stjernen foran hvert selskap",
            "og børsometeret",
            "første gang på dagtid",
            "signaldagene",
            "justeringsdagene",
            "og ki-teksten om dagen",
            "ferdige lister, egne aksjer og «innstillinger»",
        ):
            assert sak in ferdig, sak
        rundt = (
            "Rundt appen er dette også ferdig: brukertestene og README-prøvene, README-en med installasjonen "
            "samlet, ruff i CI og i testene, den oppdaterte kvalitetssikringen og et ryddigere repo."
        )
        assert rundt in status
        for sak in ("readme-en", "ruff", "kvalitetssikringen", "bmad"):
            assert sak not in ferdig, sak
        assert "resten av KI-laget" not in status and "Selve teksten lages ikke ennå" not in status
        assert "Neste i v1" not in status and "README-prøven står igjen" not in status
        assert REGELEN_FOR_EKSTRA not in status
        etter = status.split("\n### Senere, ikke i v1\n", 1)[1]
        for setning in (
            "«Ferdig» betyr flettet til main.",
            "Fra 29.10 går hentingen av seg selv hver kveld på en PC i gruppen.",
            "Detaljene står i [sprintstatusen](",
        ):
            assert setning in etter, setning
        senere = "\n".join(lister["Senere, ikke i v1"])
        assert "**Børsmeldinger:** Euronext hadde ikke gitt tillatelse til automatisert henting" in senere

    def test_lenken_til_staar_du_fast_sier_lenger_ned(self):
        """Kl. 23:46: «se «Står du fast?» lenger ned». Story 3.5i: i
        docs/installasjon.md, der «Står du fast?» staar lenger ned."""
        assert "se [«Står du fast?»](#står-du-fast) lenger ned." in _installasjonen()

    def test_beskrivelsen_foelger_koden_og_gir_ikke_raad(self):
        """Beskrivelsen som ble godkjent 11.10 kl. 23:50. Antallet aksjer er
        lengden av AKSJEUNIVERS, og antallet sjekker og navnene deres er de i
        signalberegning.py, saa README-en maa foelge naar lista endres (2.11
        og 2.12). Den sier at appen ikke gir raad (NFR-06).

        Story 9.35: innledningen er gruppens nye tekst (14.12 kl. 12:37 og
        12:50, `8476154b`, og 12:58, `eabf7369`). Sjekkene står som en liste med
        ett punkt per sjekk, i rekkefølgen fra signalberegning.py, og de samme
        tallene og setningene står i den nye ordlyden. Ville feilet hvis antallet
        aksjer, sjekkene, styrken eller taket ikke fulgte koden, eller setningen
        om råd manglet."""
        import kursdata
        import valg
        from boersometer import BRANSJER

        tekst = README.read_text(encoding="utf-8")
        innledningen = tekst.split("\n\n![", 1)[0]
        navn = re.findall(r'navn="(\w+)"', (ROT / "src" / "signalberegning.py").read_text(encoding="utf-8"))
        navn = list(dict.fromkeys(navn))
        antall = len(navn)
        punktene = [l for l in innledningen.splitlines() if l.startswith("- ")]
        assert [p.split(" – ", 1)[0] for p in punktene] == [f"- {n}" for n in navn], punktene
        assert f"Den samlede signalstyrken går fra 0 til {antall}." in innledningen
        assert f"Appen viser {len(kursdata.AKSJEUNIVERS)} aksjer på Oslo Børs som omsettes mye" in innledningen
        # Rettet 2026-12-23 (story 2.28, gruppens svar kl. 13:07): setningen har fått de 13
        # bransjene (meldingene kl. 11:40 og den om å slå sammen setningene), med tallet fra BRANSJER.
        assert (
            f"Med «Følg en aksje» kan listen utvides til {valg.TAK} aksjer, og du kan velge blant "
            f"{len(BRANSJER)} bransjer på Oslo Børs, også med de ferdige listene." in innledningen
        )
        assert "Appen gir ingen kjøps- eller salgsråd." in innledningen
        assert innledningen.endswith("\n\n" + SETNINGEN_OM_EKSTRA)
        assert "under utvikling" not in innledningen and "ikke ferdig" not in innledningen

    def test_hvorfor_bare_15_aksjer(self):
        """12.10 kl. 10:22: spoersmaalet staar i docs/hjelp.md under
        «Den ekte versjonen», rett etter «Hva med nøkkelen?». Tallet er
        lengden av AKSJEUNIVERS, saa hjelpen maa foelge naar lista endres
        (2.11 og 2.12)."""
        import kursdata

        antall = len(kursdata.AKSJEUNIVERS)
        hjelp = _hjelp()
        # Story 3.3c: «Demoen» foer «Den ekte versjonen», som i README-en.
        assert (
            hjelp.index("\n## Steg 4: mappa\n")
            < hjelp.index("\n## Demoen\n")
            < hjelp.index("\n## Den ekte versjonen\n")
        )
        ekte = hjelp.split("\n## Den ekte versjonen\n", 1)[1].split("\n## ", 1)[0]
        overskrifter = re.findall(r"^### (.+)$", ekte, re.MULTILINE)
        sporsmaal = f"Hvorfor bare {antall} aksjer?"
        assert sporsmaal in overskrifter, overskrifter
        assert overskrifter.index(sporsmaal) == overskrifter.index("Hva med nøkkelen?") + 1
        svar = ekte.split(f"### {sporsmaal}\n\n", 1)[1].split("\n\n", 1)[0]
        assert f"med {antall} aksjer" in svar
        assert "20 kall i døgnet" in svar and "opptil 18" in svar
        # Gjennomgangen av PR #31, punkt 3 (12.10 kl. 10:38): svaret
        # rett over sier hvor mange kall en henting bruker, og det tallet
        # foelger ogsaa lista.
        nokkel = ekte.split("### Hva med nøkkelen?\n\n", 1)[1].split("\n\n", 1)[0]
        # Ordgrense etter tallet, saa 1 ikke godtar «15» (Verification Gap 12.10).
        # Story 2.8: en henting er aksjene og hovedindeksen.
        assert re.search(rf"en henting bruker {antall + 1}\b", nokkel), nokkel

    def test_innhold_lenker_til_hovedoverskriftene(self):
        """Story 3.3d, punkt f (beslutningen 16.10 kl. 21:53-21:58): én linje
        «Innhold» rett under beskrivelsen, med lenker til hovedoverskriftene
        fra «Kom i gang» til «Medlemmer», i den rekkefølgen. Ville feilet med
        en lenke til en overskrift som ikke finnes, eller en som mangler.

        Story 9.35 (gruppens svar 14.12 kl. 01:53): «Kom i gang» peker på ankeret
        til hele overskriften, kom-i-gang-nedlasting-og-installasjon, og ankeret
        kom-i-gang står for lenkene fra de andre dokumentene."""
        tekst = README.read_text(encoding="utf-8")
        innhold = [l for l in tekst.splitlines() if l.startswith("**Innhold:** ")]
        assert len(innhold) == 1
        lenker = re.findall(r"\[([^\]]+)\]\(#([^)]+)\)", innhold[0])
        hoved = re.findall(r"^## (.+)$", _uten_bokser(tekst), re.MULTILINE)
        hoved = hoved[hoved.index(KOM_I_GANG[3:]) : hoved.index("Medlemmer") + 1]
        assert hoved[0] == KOM_I_GANG[3:] and lenker[0] == ("Kom i gang", _anker(KOM_I_GANG[3:])), lenker
        alle = _alle_ankrene(tekst)
        assert alle.count(_anker(KOM_I_GANG[3:])) == 1
        hoved[0] = "Kom i gang"
        assert [t for t, _ in lenker] == hoved, lenker
        for tittel, anker in lenker[1:]:
            assert anker == _anker(tittel) and alle.count(anker) == 1, anker
        assert f'<a name="kom-i-gang"></a>\n\n{KOM_I_GANG}\n' in tekst
        assert innhold[0] == "**Innhold:** " + " · ".join(f"[{t}](#{a})" for t, a in lenker)

    def test_mappestrukturen_lenker_til_stier_i_repoet(self):
        """Story 3.3d, punkt f: hver mappe og fil i «Mappestruktur» er en
        relativ lenke med samme tekst som stien, og peker på noe som finnes
        og ikke holdes ute av .gitignore. Det som ikke er i repoet, blir ikke
        lenker. Ville feilet med en lenke til data/."""
        from test_ryddighet import ignorert

        gitignore = (ROT / ".gitignore").read_text(encoding="utf-8")
        del_ = README.read_text(encoding="utf-8").split("\n## Mappestruktur\n", 1)[1].split("\n## ", 1)[0]
        punkter = [l for l in del_.splitlines() if l.startswith("- ")]
        # Story 3.3f: 8 med docs/appen/. Story 3.5a: 9 med start/ og
        # .gitattributes. Story 3.4 (24.10): 10 med docs/bilder/investorsider/.
        # Story 3.5f: 15 med filene i rota. Gruppens svar 27.10 kl. 06:31:
        # 16 med .logs/. Instruksjonen 07.11 kl. 09:10: 17 med skissene i
        # docs/skisser/2026-11-06/. Story 9.26: 18 med docs/skjermene/.
        assert len(punkter) == 18, punkter
        for punkt in punkter:
            # Hver sti i kodeformat i punktet er en lenke, ogsaa etter
            # tankestreken (gjennomgangen, BH3 og ECH4).
            assert "`" not in re.sub(r"\[`[^`]+`\]\([^)]+\)", "", punkt), punkt
        lenker = re.findall(r"\[`([^`]+)`\]\(([^)]+)\)", del_)
        # Alle lenkene, ogsaa uten kodeformat, er de i kodeformat.
        # Story 3.3e: 16 med bildet av oversikten. Story 3.3f: 18 med docs/appen/
        # og bildet av aksjesiden.
        # Story 3.5a: 20 med start/ og .gitattributes.
        # Story 3.4 (24.10): 23 med docs/bilder/investorsider/, LESMEG.md og
        # bobler.json.
        # Story 3.5f: 30 med README.md, CLAUDE.md, pyproject.toml, uv.lock,
        # .env.example, .gitignore og .mailmap. Gruppens svar 27.10 kl. 06:31:
        # 31 med .logs/. Gruppens svar 05.11 kl. 12:14 og 12:20: 36 med de fem
        # nye bildene i docs/appen/. Instruksjonen 07.11 kl. 09:10: 38 med
        # docs/skisser/2026-11-06/ og LESMEG.md der, med hele stien. Story
        # 3.5i: 40 med docs/installasjon.md i punktet for docs/ og i punktet
        # for skjermbildene, som staar der. Gruppens ønske 09.11 kl. 22:01: 41
        # med investorsiden ved 390 px i punktet for docs/appen/.
        # Flettingen av de fem storyene 10.11: «Din egen liste» og investorsiden ved 1280 px (regel 19).
        # Story 8.21 (tillegg 2): 46, med de tre nye bildene i docs/appen/.
        # Tillegg 5 til 8.22: 48, med de to nye bildene ved 390 px.
        # Story 3.3k: 52, med folg-en-aksje-demo.png, de to nye bildene og docs/appen/mobil/.
        # Story 9.21 (gruppens svar 17.11 kl. 22:18): 54, med de to nye bildene.
        # Story 9.26: 56, med docs/skjermene/ og docs/skjermene.md.
        # Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): 57, med bildesiden docs/appen/bilder.md.
        # Bilderunden 14.12: 64, med docs/appen/ekte/ og de seks bildene av den ekte versjonen.
        # Rettelsen 15.12 kl. 00:27: 66, med din-egen-liste.png og dine-egne-aksjer.png.
        assert len(re.findall(r"\]\(", del_)) == len(lenker) == 66, lenker
        sporet = _git_sporet()
        for tekst, maal in lenker:
            # Maalet er stien i teksten, relativ og uten «..» (BH4, ECH3).
            # Bildene staar med filnavnet, som foer 3.3d, etter mappa de ligger i.
            # Story 3.3f: bildet av oversikten etter docs/appen/.
            filnavn = {navn: f"docs/bilder/readme/{navn}" for navn in BILDENE.values()}
            filnavn[SKJERMBILDET.rsplit("/", 1)[1]] = SKJERMBILDET
            filnavn[AKSJESIDEBILDET.rsplit("/", 1)[1]] = AKSJESIDEBILDET
            # Gruppens svar 05.11 kl. 12:14 og 12:20: de nye bildene etter docs/appen/.
            for bildet in DE_NYE_BILDENE:
                filnavn[bildet.rsplit("/", 1)[1]] = bildet
            # Bilderunden 14.12: bildene av den ekte versjonen etter docs/appen/ekte/.
            for bildet in BILDENE_AV_DEN_EKTE:
                filnavn[bildet.rsplit("/", 1)[1]] = bildet
            # Story 3.4: filene etter docs/bilder/investorsider/.
            for navn in ("LESMEG.md", "bobler.json"):
                filnavn[navn] = f"docs/bilder/investorsider/{navn}"
            assert maal == tekst or filnavn.get(tekst) == maal, (
                tekst,
                maal,
            )
            assert not re.match(r"[a-zA-Z]+:|/|#", maal) and ".." not in maal.split("/"), maal
            sti = maal.rstrip("/")
            assert (ROT / sti).exists(), maal
            if sporet is not None:
                # Store og smaa bokstaver som i git, og noe er sporet (ECH3).
                assert any(f == sti or f.startswith(sti + "/") for f in sporet), maal
            # ignorert() leser stien som en fil, og «data/» i .gitignore
            # gjelder bare mapper, saa en mappe sjekkes med en fil inni (mutant
            # N6 overlevde foerst).
            if maal.endswith("/") or (ROT / sti).is_dir():
                sti = f"{sti}/x"
            assert not ignorert(gitignore, sti), maal
        # Linja om det som ikke er i repoet, har ingen lenker.
        ikke = [l for l in del_.splitlines() if l.startswith("Ikke i repoet:")]
        assert len(ikke) == 1 and "](" not in ikke[0]

    def test_til_faglaerer_er_fire_punkter_med_alle_lenkene(self):
        """Story 3.5h (gruppens svar 29.10 kl. 19:36, a): fire korte punkter,
        prøv appen, testene, dokumentene og prosessen, med alle lenkene fra
        før. Ville feilet hvis en lenke fra «Til faglærer» forsvant, det ble
        flere enn fire punkter, eller en lenke til et anker eller en fil
        brøt.

        Story 9.35 (00:21 og samlet1 01:23): «Til faglærer» er tatt ut, og det den
        pekte på, står i «Kom i gang», «Innhold» og «Dokumentene». Hver lenke fra
        før står fortsatt i README-en, utenom de i LENKENE_ETTER_TIL_FAGLAERER, som
        er erstattet av en annen lenke eller et anker etter en instruksjon. Ville
        feilet hvis en lenke forsvant uten å stå der, eller en lenke brøt."""
        tekst = README.read_text(encoding="utf-8")
        assert "Til faglærer:" not in tekst
        lenkene = re.findall(r"\]\(([^)\s]+)\)", tekst)
        for lenke in TIL_FAGLAERER_LENKENE:
            if lenke in LENKENE_ETTER_TIL_FAGLAERER:
                erstattet = LENKENE_ETTER_TIL_FAGLAERER[lenke]
                if erstattet is None:
                    continue
                if erstattet.startswith("anker:"):
                    assert _alle_ankrene(tekst).count(erstattet.removeprefix("anker:")) == 1, lenke
                else:
                    assert erstattet in lenkene, (lenke, erstattet)
                continue
            assert lenke in lenkene, lenke
        alle = _alle_ankrene(tekst)
        for lenke in lenkene:
            if lenke.startswith(("http://", "https://", "mailto:")):
                continue
            sti, _, anker_ = lenke.partition("#")
            if not sti:
                assert alle.count(anker_) == 1, lenke
                continue
            assert (ROT / sti).exists(), lenke
            if anker_:
                assert anker_ in _ankrene((ROT / sti).read_text(encoding="utf-8")), lenke

    def test_til_faglaerer_lenker_til_briefen_med_gjeldende_tag(self):
        """12.10 kl. 12:12: briefen var gjemt langt nede. Lista under
        «Til faglærer:» lenker til den, og taggen er den CLAUDE.md sier er
        gjeldende (regel 17). Ville feilet med en eldre tag i lista.

        Story 9.35: «Til faglærer» er tatt ut (00:21 og samlet1 01:23), og
        «Dokumentene» lenker til briefen med versjonen, ikke taggen (mockupen
        02:00, `ec26817d`). Versjonen er nummeret i den gjeldende taggen. Ville
        feilet med en eldre versjon, eller uten lenken."""
        tekst = README.read_text(encoding="utf-8")
        claude = (ROT / "CLAUDE.md").read_text(encoding="utf-8")
        gjeldende = re.findall(r"[Gg]jeldende tag er(?:\s+nå)?\s+`([^`]+)`", claude)[-1]
        nummer = re.fullmatch(r"arbeidskrav-product-brief-v(\d+)", gjeldende).group(1)
        dokumentene = _seksjonen(tekst, "Dokumentene")
        brief = [l for l in dokumentene.splitlines() if "](_bmad-output/planning-artifacts/product-brief.md)" in l]
        assert len(brief) == 1, dokumentene
        assert f"[Product Brief](_bmad-output/planning-artifacts/product-brief.md) (versjon {nummer}, " in brief[0]
        assert re.findall(r"versjon (\d+)", brief[0]) == [nummer], brief[0]


# Story 3.3g: det under «Ekstra», ordene i hvert punkt, i den rekkefoelgen
# README-en har dem. Briefen v8 lover ikke noe av det. Gjennomgangen (BH11,
# VG2, ECH5): alle sakene i punktet, og stammen «signaldag», saa ogsaa
# «signaldager» fanges.
EKSTRA = (
    # Story 8.6: børsometeret er flyttet til «Ferdig».
    # Story 8.17b: periodevalget i Min liste og børsometeret er flyttet til
    # «Ferdig» («Periodevalget på alle sidene»).
    # Nattflettingen 09.11: 8.8, 8.10, 8.10b, 10.6, 2.12, 8.11 og 8.11b er
    # flettet og flyttet til «Ferdig». Under «Ekstra» står storyene i de åpne
    # PR-ene fra ekstravinduet, #130–#136. Var signaldagene, «Vis KI-tekst»,
    # KI-teksten om dagen og å velge og bytte aksjer.
    # Flettingen av de fem storyene 10.11: de sju er flettet, og «Ekstra» har
    # storyene i de åpne PR-ene #137–#139.
    # Story 3.6 (gruppens svar 11.11 kl. 13:49): målingen av omsetningen og
    # notatene er flyttet til «Ekstra, ferdig».
    # Story 8.22 (svarene 11.11 kl. 13:49 og 14:29): «Følg en aksje» er flyttet
    # til «Ekstra, ferdig», og lista «Ekstra, hvis tiden rekker» er tom og står
    # ikke. Setningen om regelen for det ekstra (14:48) står.
)

# Story 3.6 (gruppens svar 11.11 kl. 13:49): den fjerde lista, «Ekstra,
# ferdig», rett etter «Ferdig», med det ekstra som er flettet. «Ferdig»
# lister det appen kan, og det briefen lover.
EKSTRA_FERDIG = (
    ("målingen av omsetning",),
    # Story 8.37a: uten kjøpene og salgene ved et notat, som er tatt bort.
    # Story 9.35 (mockupen 14.12 kl. 02:00, `ec26817d`): «Notatkort» i stedet for «egne notater».
    ("notatkort", "panel"),
    # Story 9.35 (mockupen 02:00 og 8.47, avgjort som flettet 14.12 kl. 18:35): ikonet står i
    # punktet om installasjonen uten valg. Snarveien står også under «Senere, ikke i v1» (Mac).
    ("installasjonen uten valg", "ikonet i fanen"),
    # Story 8.22 (svaret 11.11 kl. 13:49): del B er flettet.
    # Story 8.29 (svarene 13.11 kl. 10:32-11:02 og ønsket kl. 20:35): «Din egen liste: kom i gang».
    # Story 9.35 (mockupen 02:00): i samme punkt som de faste bransjene.
    # Gruppens beskjed 14.12 kl. 21:00: «Din egen liste» har nøkkelstatusen og ferdige lister,
    # ikke lenger «kom i gang» i tre steg (_egne.html etter #226).
    # Gruppens svar 16.12 kl. 23:38: punktet om omsetningen i «Følg en aksje» står under
    # «Senere, ikke i v1», så saken er «Følg en aksje» med hele lista, som punktet i «Ekstra».
    ("faste bransjer", "«følg en aksje» med hele lista", "«din egen liste» med nøkkelstatusen og ferdige lister"),
    # Story 8.25 (svaret 11.11 kl. 13:49): omvisningen er flettet.
    # Story 8.37c: «Omvisning» erstatter de to knappene.
    # Story 9.35 (mockupen 02:00): de to delene med navn.
    ("«omvisning»", "i to deler"),
    # Story 9.35 (mockupen 02:00): tilbake-lenken.
    ("tilbake-lenken",),
    # Story 8.19 (tillegg 5 til 10.11, svaret 12.11 kl. 20:04): linja bak «Oppdatert» er flettet.
    # Rettet 2026-12-23 (story 2.28, gruppens svar kl. 12:56): slått sammen med «Kurser om morgenen» til
    # punktet «Hentingen», så lista har 8 punkter. Var («oppdatert», «nye kurser tidligst») og et eget punkt.
    ("forrige børsdag", "«oppdatert»", "nye kurser tidligst"),
    # Story 8.28 (tillegg 2 til 9.11, svarene 12.11 kl. 20:04 og 20:06): lista er flettet.
    # Rettet 2026-12-20 (story 8.53, gruppens svar kl. 21:20): lista heter «De 18 mest omsatte». Var «de 15 mest omsatte».
    ("«de 18 mest omsatte»", "ferdig liste"),
    # Story 8.55 og 8.58 (gruppens svar 30.12 kl. 20:00): nytt punkt, så lista har 9 punkter.
    ("«slett linja» med «angre»", "«legg til i lista»"),
)


def _uten_daterte_linjer(tekst: str) -> str:
    """Teksten uten de daterte linjene (*Lagt til …* og *Rettet …*), som er
    historikk og kan sitere det gamle."""
    return "\n".join(l for l in tekst.splitlines() if not re.match(r"\*(Lagt til|Rettet) ", l))


class TestReadmeDemoenAnbefales:
    """Story 3.3g, punkt d (gruppens svar 19.10 kl. 14:46, 14:48 og 16:12):
    README-en anbefaler demoen for faglaerer og sensor, som briefen v8 og
    tilbakemeldingen 06.10 sier, den lokale modellen er valgfri, og «Neste i
    v1» har bare det briefen lover."""

    def test_kom_i_gang_anbefaler_den_ekte_versjonen(self):
        """Ville feilet hvis «Vi anbefaler den ekte versjonen» kom tilbake,
        også med en annen ordlyd («Likevel anbefaler vi …», «… anbefales»,
        «Anbefalt» i tabellen), eller hvis «Kom i gang» ikke begynte med
        anbefalingen av demoen (gjennomgangen, ECH1 og ECH2).

        Story 9.35 (gruppens svar 14.12 kl. 13:50 og 13:55, `f092764c` og
        `42295757`, 14:05, `0530ff51`, og 14:35, `31809510`): anbefalingen er
        snudd, så testen het test_kom_i_gang_anbefaler_demoen_for_faglaerer_og_sensor
        til da. «Kom i gang» og installasjonen anbefaler den ekte versjonen,
        ordrett, og «(anbefalt)» står bare ved den ekte versjonen, én gang i
        hver fil. Pila til demoen heter «Demoen: uten nøkkel». Sjekkene fra
        test_ingen_anbefalt_ved_den_ekte_versjonen, som er pensjonert, står her:
        ankrene og at ingen lenker går til det gamle ankeret. Ville feilet hvis
        demoen ble anbefalt igjen, et ord med «anbefal» kom til eller falt ut,
        eller et anker forsvant."""
        tekst = README.read_text(encoding="utf-8")
        installasjonen = _installasjonen()
        assert (
            _kom_i_gang()
            .lstrip("\n")
            .startswith(
                "Én ZIP-fil inneholder både den ekte versjonen og demoen.\n\n"
                "Vi anbefaler at du prøver den ekte versjonen først. "
            )
        ), _kom_i_gang()[:200]
        foerste = installasjonen.lstrip("\n").split("\n\n", 1)[0]
        assert foerste == ANBEFALINGEN_I_INSTALLASJONEN, foerste
        assert _seksjon(VELG_VEI_PIL).startswith("Den ekte versjonen er for å prøve løsningen med kurser fra EODHD.")
        assert re.findall(r"anbefal\w*", tekst, re.IGNORECASE) == ["anbefaler", "anbefalt"], re.findall(
            r"\w*anbefal\w*", tekst
        )
        assert re.findall(r"anbefal\w*", installasjonen, re.IGNORECASE) == ["anbefaler", "anbefalt"], re.findall(
            r"\w*anbefal\w*", installasjonen
        )
        assert tekst.count("(anbefalt)") == 1 and f"\n### {DOBBELTKLIKKET}\n" in tekst
        assert DOBBELTKLIKKET == "Den ekte versjonen (anbefalt)"
        assert installasjonen.count("(anbefalt)") == 1
        assert f"[{DOBBELTKLIKK_LENKE}](../README.md#{DOBBELTKLIKK_ANKER}) (anbefalt):" in installasjonen
        assert '<summary><a name="demoen"></a>Demoen: uten nøkkel</summary>' in installasjonen
        assert '<summary><a name="den-ekte-versjonen"></a>Den ekte versjonen: ' in installasjonen
        assert re.search(r"anbefal", _uten_daterte_linjer(_hjelp()), re.IGNORECASE) is None
        assert _alle_ankrene(tekst).count("den-ekte-versjonen") == 1
        assert _alle_ankrene(installasjonen).count("den-ekte-versjonen") == 1
        # Lenken til ankeret står i installasjonen. I README-en sto den under «Til faglærer», som
        # er tatt ut (00:21 og samlet1 01:23); ankeret står for EKTE_VERSJONEN_URL i appen.
        assert "](#den-ekte-versjonen)" in installasjonen and "](#den-ekte-versjonen)" not in tekst
        for sti in [README, *ROT.glob("docs/**/*.md"), *ROT.glob("_bmad-output/**/*.md")]:
            if "ai-prompts" in sti.parts:
                continue
            assert "#den-ekte-versjonen-anbefalt" not in sti.read_text(encoding="utf-8"), sti

    def test_delen_om_den_lokale_modellen_sier_at_den_er_valgfri(self):
        """Ville feilet hvis «valgfri» ble tatt bort fra overskriften eller
        første setning, eller hvis innholdet under falt ut. Story 9.35 (gruppens
        svar 14.12 kl. 13:50 og 13:55, `f092764c`): første setning er kortere og
        nevner ikke lenger vurderingen av appen, ordrett."""
        knappene = _detaljer(_seksjon("Mer for den som vil"))
        modell = [s for s in knappene if s.startswith("Den lokale modellen")]
        assert modell == ["Den lokale modellen for KI-teksten (valgfri)"], list(knappene)
        tekst = knappene[modell[0]]
        assert tekst.startswith(
            "Den lokale modellen er valgfri. Appen virker uten KI-tekst, og demoen trenger den ikke, fordi den "
            "har ferdige KI-tekster. "
        ), tekst[:200]
        assert "docker compose exec ollama ollama pull gemma4:e4b" in tekst
        assert "Slå av KI-teksten: sett `OSE_KI_TJENESTE=av` i `.env`." in tekst

    def test_interesse_handelsvolum_oeverst(self):
        """Ville feilet hvis beskrivelsen øverst sa «interesse» uten
        forklaringen, eller hvis forklaringen sto et annet sted enn i
        beskrivelsen (gjennomgangen, BH7 og VG3). Story 9.35 (gruppens
        innledning 14.12 kl. 12:37 og 12:50, `8476154b`): forklaringen er
        punktet «Interesse – Handles det flere aksjer enn vanlig?», ordrett, i
        innledningen, ikke «(handelsvolum)»."""
        tekst = README.read_text(encoding="utf-8")
        innledningen = tekst.split("\n\n![", 1)[0]
        assert "\n- Interesse – Handles det flere aksjer enn vanlig?\n" in innledningen
        assert tekst.count("Handles det flere aksjer enn vanlig?") == 1
        assert "(handelsvolum)" not in tekst
        assert "(handelsvolum)" not in _installasjonen()

    def test_ingen_av_de_ekstra_staar_under_neste_i_v1(self):
        """Svaret kl. 14:48: det briefen ikke lover, står under «Ekstra,
        hvis tiden rekker». Svaret kl. 16:12: egen nøkkel er v1. Ville feilet
        hvis et ekstra punkt ble flyttet til «Neste i v1», eller NewsWeb kom
        tilbake i punktet om lenkene. Story 8.3: Min liste er flyttet til
        «Ferdig», og «Neste i v1» har de tre som er igjen. Story 10.5: lenken
        til investorsiden er flyttet til «Ferdig», og to står igjen. Story
        2.7b: historikken er flyttet til «Ferdig», og én står igjen. Story
        10.7: egen nøkkel er flyttet til «Ferdig», og README-rettingen står
        igjen (svarene 21.10 kl. 22:51 og 22.10 kl. 00:09).

        Story 9.35 (instruksjonen 14.12 kl. 00:24 og mockupen 02:00, `ec26817d`):
        «Neste i v1», «Ekstra, hvis tiden rekker» og setningen om regelen for
        «Ekstra» er tatt ut, og «Senere, ikke i v1» står sist. Ville feilet hvis
        en av dem kom tilbake, et ekstra punkt sto i «Ferdig» eller «Senere», et
        punkt i «Ekstra, ferdig» manglet sakene i EKSTRA_FERDIG, eller NewsWeb
        kom tilbake."""
        tekst = README.read_text(encoding="utf-8")
        status = tekst.split("\n## Status\n", 1)[1].split("\n## ", 1)[0]
        lister = _statuslister(status)
        assert list(lister) == ["Ferdig", "Ekstra, ferdig", "Senere, ikke i v1"], list(lister)
        assert "Neste i v1" not in status and "Ekstra, hvis tiden rekker" not in status
        assert sum("min liste" in p.lower() for p in lister["Ferdig"]) == 1, lister["Ferdig"]
        assert not any("brukertest" in p.lower() for punkter in lister.values() for p in punkter), lister
        assert "Rundt appen er dette også ferdig: brukertestene og README-prøvene, " in status
        assert sum("lenken til investorsiden" in p.lower() for p in lister["Ferdig"]) == 1, lister["Ferdig"]
        ekstra_ferdig = [p.lower() for p in lister["Ekstra, ferdig"]]
        assert len(ekstra_ferdig) == len(EKSTRA_FERDIG), ekstra_ferdig
        andre = [p.lower() for navn in ("Ferdig", "Senere, ikke i v1") for p in lister[navn]]
        for punkt, saker in zip(ekstra_ferdig, EKSTRA_FERDIG, strict=True):
            for sak in saker:
                assert sak in punkt, (sak, punkt)
                assert not any(sak in p for p in andre), (sak, andre)
        assert "newsweb" not in status.lower()
        assert REGELEN_FOR_EKSTRA not in status


# Story 3.3h (gruppens svar 20.10 kl. 10:14-10:19): det README-en hadde foer
# pilene kom, telt i README-en paa main foer grenen (013be41). Stegene med
# tittelen i fet skrift, eller hele linja i lista for uv, kommandoene i
# boksene uten spraak og maalene for lenkene, med antallet.
# Story 3.5g (gruppens svar 26.10 kl. 23:00): de fem nummererte stegene i
# dobbeltklikket, med tittelen i fet skrift.
STEGENE_I_DOBBELTKLIKKET = (
    "1. **Last ned koden**",
    "2. **Pakk ut.**",
    "3. **Åpne `G74-lund-osen-main` og dobbeltklikk «Start demoen».**",
    # Story 8.47 (gruppens svar 13.12 kl. 21:55): vinduet spør ikke om uv.
    "4. **Vent.**",
    "5. **Lukk vinduet**",
)
STEGENE_FOER_3_3H = (
    "1. **Installer og start Docker Desktop**",
    "2. **Last ned koden.**",
    "3. **Åpne PowerShell**",
    "4. **Skriv `cd` og et mellomrom**",
    "5. **Start demoen.**",
    "6. **Åpne http://127.0.0.1:8000**",
    "7. **Stopp**",
    "5. **Hent en nøkkel.**",
    "6. **Legg inn nøkkelen, bare første gang.**",
    "7. **Start appen.**",
    "8. **Hent kursene**",
    "9. **Stopp**",
    "1. Installer avhengighetene:",
    "2. Lag demobasen, `data/db/demo.db`:",
    "3. Start demoen på http://127.0.0.1:8000:",
    "1. Bare første gang: kopier malen, og fyll inn `EODHD_API_KEY` i `.env`:",
    "2. Hent kurser:",
    "3. Start webserveren på http://127.0.0.1:8000:",
)
KOMMANDOENE_FOER_3_3H = {
    "docker compose up --build demo": 2,
    "docker compose --profile demo down": 2,
    "cp .env.example .env": 2,
    "notepad .env": 1,
    "open -e .env": 1,
    "docker compose up --build": 2,
    "docker compose run --rm hent": 1,
    "docker compose down": 1,
    "uv sync": 2,
    "uv run python src/demo.py": 1,
    "uv run python src/app.py --demo": 1,
    "uv run python src/fetch_prices.py": 1,
    "uv run python src/app.py": 1,
    "docker compose --profile ki up -d ollama": 2,
    "docker compose exec ollama ollama pull gemma4:e4b": 1,
    "docker compose --profile ki down": 1,
    'powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"': 1,
    "curl -LsSf https://astral.sh/uv/install.sh | sh": 1,
    "uv run pytest": 1,
}
# Story 9.35: lenkene fra LENKENE_FOER_3_3H som står færre ganger i README-en enn før, og hvor
# mange ganger færre. «Til faglærer» er tatt ut (instruksjonene 14.12 kl. 00:21 og samlet1 01:23),
# så lenkene som sto både der og i «Dokumentene», står én gang. Resten står med grunnen.
LENKENE_BORTE_ETTER_MALEN = {
    # «Til faglærer», og «Tester» lenker til ankeret kjoer-testene (01:08–01:23).
    "docs/kvalitetssikring.md": 2,
    # «Innhold» lenker til ankeret til hele overskriften (01:53); ankeret kom-i-gang står.
    "#kom-i-gang": 1,
    "#tester": 1,
    "_bmad-output/planning-artifacts/product-brief.md": 1,
    "_bmad-output/planning-artifacts/tilbakemelding-product-brief.md": 1,
    # Gruppens mal 02:00 (`ec26817d`): «Dokumentene» lenker til mappa med PRD-en.
    "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md": 1,
    "_bmad-output/planning-artifacts/architecture/architecture-G74-lund-osen-2026-09-22/ARCHITECTURE-SPINE.md": 1,
    "_bmad-output/planning-artifacts/epics.md": 1,
    "docs/innlevering.md": 1,
    "docs/reflection-log.md": 1,
    "docs/ai-prompts/": 1,
    "docs/vurderingsmatrise.md": 1,
    # Installasjonen av uv står i «Kjør testene selv» i kvalitetssikringen (01:08–01:23).
    "https://docs.astral.sh/uv/getting-started/installation/": 1,
    # Ikke i gruppens mal 02:00 (`ec26817d`). docs/kilder-og-rettigheter.md, som «Dokumentene»
    # lenker til, lenker til e-posten til EODHD og nevner den til Euronext med stien.
    "docs/epost-til-eodhd.md": 1,
    "docs/epost-til-euronext.md": 1,
}
LENKENE_FOER_3_3H = {
    "https://github.com/IBE160-2026/G74-lund-osen/actions/workflows/tester.yml/badge.svg": 1,
    "https://github.com/IBE160-2026/G74-lund-osen/actions/workflows/tester.yml": 1,
    "docs/appen/oversikten-demo.png": 2,
    # Story 10.2e (svaret 24.10 kl. 23:23, b): bildet viser BRFE. Var KVST.
    "docs/appen/aksjesiden-brfe-demo.png": 2,
    "#kom-i-gang": 1,
    "#status": 1,
    "#tester": 3,
    "#dokumentene": 1,
    "#mappestruktur": 1,
    "#medlemmer": 1,
    # Story 3.5f: «Felles for begge» heter «Med Docker Desktop».
    "#med-docker-desktop": 1,
    "#demoen": 1,
    "#den-ekte-versjonen": 1,
    "_bmad-output/planning-artifacts/product-brief.md": 2,
    "_bmad-output/planning-artifacts/tilbakemelding-product-brief.md": 2,
    "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md": 1,
    "_bmad-output/planning-artifacts/architecture/architecture-G74-lund-osen-2026-09-22/ARCHITECTURE-SPINE.md": 2,
    "_bmad-output/planning-artifacts/epics.md": 3,
    "docs/innlevering.md": 2,
    "docs/kvalitetssikring.md": 3,
    "docs/reflection-log.md": 2,
    "docs/ai-prompts/": 2,
    "docs/vurderingsmatrise.md": 2,
    "https://docs.astral.sh/uv/": 3,
    "#står-du-fast": 1,
    "https://www.docker.com/products/docker-desktop/": 1,
    "docs/bilder/readme/engine-running.png": 2,
    "https://github.com/IBE160-2026/G74-lund-osen": 1,
    "docs/bilder/readme/github-download-zip.png": 2,
    "docs/hjelp.md#står-det-zip-til-slutt-i-linja": 1,
    "docs/bilder/readme/powershell-mappa.png": 2,
    "https://eodhd.com/register": 1,
    "#mer-for-den-som-vil": 1,
    "docs/hjelp.md": 3,
    "_bmad-output/implementation-artifacts/sprint-status.yaml": 1,
    "https://docs.astral.sh/uv/getting-started/installation/": 1,
    "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/": 1,
    "_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/relevanseksperiment.md": 1,
    "_bmad-output/planning-artifacts/designregler.md": 1,
    "_bmad-output/planning-artifacts/designutdrag-2026-10-13.md": 1,
    "_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-28.md": 1,
    "_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-08.md": 1,
    "_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-13.md": 1,
    "_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-19.md": 1,
    "docs/kilder-og-rettigheter.md": 1,
    "docs/epost-til-eodhd.md": 1,
    "docs/epost-til-euronext.md": 1,
    "_bmad-output/implementation-artifacts/": 1,
    "docs/ux-logg.md": 1,
    "docs/kontroll-2026-09-22.md": 1,
    "docs/kontroll-2026-09-22-plan.md": 1,
    "docs/kontroll-2026-09-26.md": 1,
    "src/": 1,
    "tests/": 1,
    "docs/": 1,
    "docs/bilder/readme/": 1,
    "docs/appen/": 1,
    "_bmad-output/": 1,
    ".github/": 1,
    "Dockerfile": 1,
    "compose.yaml": 1,
    ".dockerignore": 1,
    "_bmad/": 1,
    ".claude/skills/": 1,
}

# Gjennomgangen av 3.3h (ECH2): sha256 av innholdet i hver pil, det samme
# som delen under overskriften paa main foer grenen (013be41).
# Story 3.3i (U55): den ekte versjonen fikk avsnittet om at appen er gratis,
# og hva gratiskontoen og et betalt abonnement hos EODHD gir, foer steg 5.
# Stegene staar uendret. Var fd359e96... (spesifikasjonen 3.3i).
# Gjennomgangen av 3.3i: demoen sier i steg 6 at demolinja har en lenke til
# den ekte versjonen (VG8), og pila til den ekte versjonen at de 4 kallene som
# er igjen, gaar til nye forsoek (BH5). Var b3f50242... og 36cc2505....
# Story 2.3c: steg 8 sier at foerste henting gaar naar som helst, og at den
# foer kl. 22 en boersdag gir forrige boersdag. Var 542c8991....
# Story 8.1 (instruksjonen 23.10 kl. 14:38, gruppens svar kl. 15:52): lenken
# til skjemaet docs/brukertest.md i «Dokumentene» (regel 19). Var d05514d3....
# Story 3.5a: start/ og .gitattributes i «Mappestruktur» (regel 19). Var
# d157a170....
# Story 3.4 (godkjent 24.10 kl. 13:43): docs/bilder/investorsider/ i
# «Mappestruktur» (regel 19). Var 0d1a51a6....
# Story 10.2e (gruppens svar 24.10 kl. 23:23, b): bildet av aksjesiden i
# «Mappestruktur» er BRFE (regel 19). Var 852cb13b....
# Story 3.5f: hver fil og mappe i rota i «Mappestruktur» (regel 19). Var
# 7ed8bbe8....
# Gruppens svar 27.10 kl. 06:31: .logs/ og skillen sesjonslogg fra faglærer
# i «Mappestruktur» (regel 19). Var a363fbd7....
# Story 2.3d: jobben som henter hver kveld i punktet om start/ i
# «Mappestruktur» (regel 19). Var 0fe44843....
# Gruppens svar 02.11 kl. 22:15 (D): lenken til docs/brukslogg.md i
# «Dokumentene» (regel 19). Var 409a3f8b....
# Gruppens svar 05.11 kl. 12:14 og 12:20: de fem nye bildene i docs/appen/ i
# «Mappestruktur» (regel 19). Var 677fa094....
# Instruksjonen 07.11 kl. 09:10: skissene i docs/skisser/2026-11-06/ i
# «Mappestruktur» (regel 19). Var 6e34d0b2....
# Story 8.20c (U75): steg 5 sier hva man gjoer med en konto hos EODHD fra
# foer. Var 3bb398cd....
# Story 3.4h (regel 19): steg 6 i «Demoen» sier at boblen nederst på aksjesiden
# går til en side i appen. Var f124a92b....
# Story 3.5i (regel 19): «Dokumentene» og «Mappestruktur» lenker til
# docs/installasjon.md. Var 7ba6eada... og 0c6df769.... Pilene til demoen og
# den ekte versjonen staar uendret i docs/installasjon.md, med samme avtrykk.
# Story 8.38 (AK16, spørsmål 15): steg 6 i demoen siterer stripa, «Demoversjon:
# oppdiktede selskaper og kurser.», ikke «Eksempeltall: …». Var a49a8d06....
# Story 8.42 (spørsmål 1, gruppens svar 10.12 kl. 20:05): lenken til
# docs/ordlista.md i «Dokumentene» (regel 19). Var 69930f82....
AVTRYKK_I_PILENE = {
    "Demoen": "ae72717351723f755caa09ace988599d2ae7f0450f8cf3afdc7b0aa98765996e",
    # Story 9.14 (regel 19): kallene med 18 aksjer i «Den ekte versjonen» i
    # docs/installasjon.md. Var c087d5b9....
    # Story 8.46 (AK9, regel 19, godkjent 13.12 kl. 22:45): kallet for lista over
    # Oslo Børs i «Den ekte versjonen», fra 7a725a35, der avtrykket ikke ble satt
    # på nytt (funnet 14.12 da T13 ble rettet). Var b28b0866....
    # Gjennomgangen av 8.46, T13 (ECH4): «unntatt første gang, da lista tar det».
    # Var 4c44ab69....
    # Story 9.35 (gruppens svar 14.12 kl. 13:50 og 13:55, `f092764c`): avsnittet om kallene og prisene
    # er skrevet som i README-en. Var 5070de9c....
    # Rettet 2026-12-23 (story 2.28, AK3 i gjennomgangen, gruppens svar kl. 13:20): steg 8 sier
    # at forrige børsdag hentes før kl. 22 når den mangler, ikke bare første gang. Var 40d4fc43....
    # Story 8.57 (C7, gruppens svar 28.12 kl. 12:22): 19 kall når du følger 18 aksjer. Var cb7c24d4....
    # Rettet 2026-12-29 (story 8.59, AK3 i 8.57, D8): «Med 18 aksjer er 1 til overs …», så 19 kall
    # står én gang. Var 0461900a....
    "Den ekte versjonen": "3b4db579361fa0d620ea33dafdf0505c8cd411c33f2fb742dff1bfb2c3333e3c",
    # Instruksjonen 08.11 kl. 13:00 (regel 19): utdraget fra designtavla 08.11
    # i «Dokumentene». Var d80b9ef9..., og cda0d0fd... med «kort fortalt»,
    # som test_de_gamle_ordene_staar_ikke_igjen ikke tillater.
    # Story 8.22 (regel 19): kontrollsjekken av bransjene 10.11. Var cd15079a....
    # Story 9.11 (regel 17 og 19): PRD-en lenker til tilbakemeldingen 12.11 og
    # endringsloggen. Var 79d0a921....
    # Story 9.12 (regel 17 og 19): technology.md fra faglærer 12.11, med flettingen av main (9.11) 13.11.
    # Var 997300f2....
    # Story 9.14 (regel 19): brukertesten er tatt 10.11. Var a1d849f7....
    # Story 9.17 (regel 19): lenken til den heuristiske evalueringen 17.11. Var a6a3c718....
    # Story 9.20 (regel 19): lenken til «Teknologi og nøkler». Var ddd2a64b....
    # Story 9.20 (regel 19): svaret på tilbakemeldingen på PRD-en og sporingen. Var d3d21297....
    # Story 9.24 (regel 19): lenken til UX-spesifikasjonen, DESIGN.md og EXPERIENCE.md. Var eddf4e73....
    # Story 9.26 (regel 19): lenken til siden med skjermene. Var ee9a0fc8....
    # Story 9.30 (regel 19): lenken til historien om designen. Var c0e15cc0....
    # Gjennomgangen av 9.34 (AKF8): brukertest 2 er tatt 05.12. Var 74b22f5e....
    # Story 9.35 (mockupen 14.12 kl. 02:00, `ec26817d`, og samlet1 01:23): «Dokumentene» står synlig,
    # uten pil, med de to linjene «Plan og krav» og «Arbeidsprosess og kvalitet». Avtrykket er av
    # delen under overskriften, uten streken under, og har plassholderne for 8.48,
    # bildehistorikken og refleksjonsrapporten. Settes på nytt når de fylles. Var bd0c8136....
    # Gruppens svar 15.12 kl. 10:19 (steg 1 d): «README er oppdatert 15.12.» Var 9575b944....
    # Rettet 2026-12-23 (story 2.28, gruppens svar kl. 12:56): «README er oppdatert 23.12.» Var dc7970c7....
    # Rettet 2026-12-30 (gruppens svar kl. 20:00): «README er oppdatert 30.12.» Var f6f0882a....
    "Dokumentene": "36704e2082dd90acdae81c49ce726121f502873e993223cc45defd82de1bd821",
    # Instruksjonen 08.11 kl. 13:00 (regel 19): skissene fra 06.11 ble
    # bygget 07.11 i 8.20a, 8.20b og 3.4h. Var 19ecc179....
    # Gruppens ønske 09.11 kl. 22:01 (regel 19): investorsiden ved 390 px i
    # punktet for docs/appen/. Var 2b262698....
    # Flettingen av de fem storyene 10.11 (regel 19): «Din egen liste» og
    # investorsiden ved 1280 px i punktet for docs/appen/. Var bea5b6e1....
    # Story 8.21 (tillegg 2): og de tre nye bildene. Var cd526f3e....
    # Story 3.6 (gjennomgangen, ECH12): snarveien under start/. Var e4171fa9....
    # Tillegg 5 til 8.22 (regel 19): «Følg en aksje» og notatene for BRFE ved 390 px. Var e4171fa9....
    # Flettingen av main (3.6) inn i 8.22: begge endringene. Var 55c0a57b... og 3ea3433e....
    # Story 3.7 (regel 19): under start/ står at snarveien spør før nettleseren, og
    # spørsmålet om KI-modellen. Var 66d98675....
    # Story 3.3k (regel 19): punktet for docs/appen/ med bildene i rekkefølgen fra
    # README-en, de to nye og docs/appen/mobil/. Var 59b2a3fe....
    # Story 9.21 (gruppens svar 17.11 kl. 22:18, regel 19): de to nye bildene i punktet for
    # docs/appen/, i rekkefølgen fra README-en. Var 6c588c03....
    # Story 9.26 (regel 19): docs/skjermene/ med bildene til siden med skjermene. Var 2d8615fb....
    # Story 9.31 (regel 19): lenken til bildesiden i punktet for docs/appen/. Var 9032907b....
    # Story 9.35 (mockupen 02:00 og samlet1 01:23): punktene i «Mappestruktur» etter malen, med
    # plassholderne for 8.48 og bildehistorikken i punktet for docs/appen/. Settes på nytt når de
    # fylles. Var 20112b40....
    # Bilderunden 14.12: punktet for docs/appen/ nevner den ekte versjonen og docs/appen/ekte/. Var 38a963d5....
    # Rettelsen 15.12 kl. 00:27: og din-egen-liste.png og dine-egne-aksjer.png. Var 78420ac3....
    # Story 2.28 del 3 (svar 1a 27.12 kl. 20:15, regel 19): punktet for start/ nevner
    # skriptene for nattkjøringen kl. 02:15. Var 3b240ae8....
    # Rettet 2026-12-30 (gruppens svar kl. 20:03): punktet for start/ er kortet ned til to
    # setninger. Var aaf97111....
    # Rettet 2026-12-30 (gruppens svar kl. 20:58): «snarveien på skrivebordet i Windows» står igjen
    # i punktet for start/, som test_ikonet_og_snarveien_3_6.py krever. Var 4842b79b....
    "Mappestruktur": "b9552da09be6f57d1b0682d538d4f1e47622d81394670bf6b6181ddf829868b9",
}

# Story 3.5g (gruppens svar 26.10 kl. 23:00): sha256 av innholdet i de nye
# pilene i «Kom i gang». «Du trenger», «Uten Docker, med uv», «Slik virker
# dobbeltklikket» og «Står du fast?» er det samme som delen under
# overskriften (eller avsnittet «Du trenger») på main foer grenen (54d4714),
# byte for byte, regnet av `git show 54d4714:README.md` (spesifikasjonen
# 3.5g). «Demoen og den ekte versjonen» er resten av det foerste avsnittet,
# tabellen og «Velg vei», der lenketeksten til dobbeltklikket er «Enklest:
# dobbeltklikk», uv ikke lenger staar «under «Mer for den som vil»», og
# demoen staar først «i stegene for Docker og uv», ikke «i stegene under».
# «Med Docker Desktop» var også lik til gjennomgangen av 3.5g (BH2, ECH6,
# VG4): «Tabellen over» er «Tabellen i pila «Demoen og den ekte versjonen»».
# Var 386c91b5... og dc27ef47.... Pilene til demoen og den ekte versjonen
# har sine avtrykk i AVTRYKK_I_PILENE, uendret. Gruppens svar 27.10 kl.
# 06:09, b (ECH7): hver henvisning til et steg i «Står du fast?» sier at den
# gjelder Docker, som «steg 4 med Docker». Var 26143167.... Svarene 28.10
# kl. 11:19 og 11:23 (e): tabellen er tatt ut av pila «Demoen og den ekte
# versjonen» og står øverst, og pila til Docker lenker dit. Var d9bc0617...
# og 44485fc5.... Story 8.20c (U75): avsnittet om noekkelen i «Slik virker
# dobbeltklikket» sier hva man gjoer med en konto fra foer. Var 9066cc12....
# Story 3.5i: pilene staar i docs/installasjon.md, med stiene rettet for
# mappa docs/, og «øverst i README-en» i «Velg versjon» (gruppens svar 08.11
# kl. 11:24). Med stiene rettet tilbake gir pilene avtrykkene fra foer, sjekket
# én gang under byggingen. Var aa699409..., bed9f253..., 2efeb526...,
# d878f1a0... og c75b3ea0.... «Du trenger» er uendret.
AVTRYKK_I_KOM_I_GANG = {
    # Story 9.35 (gruppens svar 14.12 kl. 14:35, `31809510`): lenketeksten «Den ekte versjonen».
    # Var a21fbc0c....
    # Rettet 2026-12-23 (story 2.28, AK3 i gjennomgangen, gruppens svar kl. 13:20): forrige børsdag
    # hentes før kl. 22 når den mangler, også første gang. Var ec005ad0....
    VELG_VEI_PIL: "4ee4bc87c621389906e510187aaad0a61ff5ee631e9808dfd657bd5ca67acecc",
    # Story 9.35 (gruppens svar 14.12 kl. 15:20, `29675689`): Mac er ikke prøvd. Var edb9feea....
    "Du trenger": "91951d9cac636e4b5bfc5806cabed2ffc1e8958e731e0f7e0d1122da1ce2a9a8",
    # Story 9.35 (svarene 14.12 kl. 14:05–15:10, `bcc2f20f`): «Velg versjon» lenker til tabellen
    # under den nye overskriften. Var 440935de....
    "Med Docker Desktop": "7bc7de2abce95d58824729f5d39fc1c62a8c97b50bdd0141000f55daea656e60",
    "Uten Docker, med uv": "a1d3d1cf96d7b4b5a0e9f1428ed3876b508939fe326ab67bfeabaa9b63dbc3f0",
    # Story 3.6 (del C): snarveien og at mobil kommer senere. Var 6cd3d9de....
    # Story 3.6 (svaret 11.11 kl. 13:47, spørsmål 8): setningen om en snarvei
    # til en annen kopi. Var d8dccde4....
    # Gjennomgangen av spørsmål 8 (ECH1): fila for neiet heter «snarvei-nei…».
    # Var 3a938e6a....
    # Story 3.7 (regel 19): spørsmålet om KI-teksten i den ekte versjonen, og at
    # snarveien spør før nettleseren og venter høyst 30 sekunder. Var 1f7571e7....
    # Story 9.19 (gruppens svar 17.11 kl. 18:26, regel 19): «Mobil kommer kanskje senere.»
    # Var f9b7a68d....
    # Story 9.34 (gruppens svar 09.12 kl. 21:08 og 21:20): ZIP-steget og nøkkelen i tre steg.
    # Var 48ad48ed.... Gjennomgangen (BL8): «og vinduet viser tre steg». Var 21429af6....
    # Gruppens svar 10.12 kl. 11:40 (T2): «I en klon stopper vinduet», uten den doble setningen. Var 395031c7....
    # Story 8.46 (AK9, regel 19, godkjent 13.12 kl. 22:45): «og første gang lista over aksjene på
    # Oslo Børs», fra 7a725a35, der avtrykket ikke ble satt på nytt (funnet 14.12). Var 8e8b0b1d....
    # Story 8.47 (regel 19): uv, KI-teksten, snarveien og nøkkelen uten spørsmål, og adressen og lenken. Var 8e8b0b1d....
    # Story 8.47, svaret 14.12 kl. 01:08: nøkkelen og lenken i det gamle konsollvinduet. Var 15887591....
    # Story 8.47, svaret 14.12 kl. 01:22: gruppens linje i det gamle konsollvinduet. Var 584c02c2....
    # Story 8.47, tillegget 14.12 kl. 01:44: boksen, dashbordet og stjernene på Mac. Var 8fc02062....
    # Story 8.47, svaret 14.12 kl. 01:47: korte linjer og loggfila. Var 65386783....
    # Story 8.47, svaret 14.12 kl. 02:05: et høyreklikk eller Cmd+V på Mac. Var 13fa688d....
    # Fletting av main med 8.46 (e051fc10) inn i 8.47 (8.46 og 8.47 endret begge pila): regnet ut på nytt 14.12, uten nye bilder. Var 309ca7d3... og f49a59cb....
    # Story 8.47, T2 (gruppens svar 14.12): nøkkelen sjekkes med /api/user før den lagres. Var 5211722e....
    # Story 8.47, T7 (gruppens svar 14.12): linja med adressen er tilbake på Mac. Var d1447875....
    # Fletting av main med 8.47 (#225, 8d95a9ae) inn i README-grenen (9.35): pila har både 8.47 og
    # sjekk_noekkel.py og ki_last.py fra 9.35 (`cc9306ce`). Var 0e314ee7... og 8e368460....
    # Story 2.28 del 3 (gruppens svar 27.12 kl. 20:53): vinduet fra kl. 22 og
    # dagen_ferdig.py. Var 4a815c46....
    "Slik virker dobbeltklikket": "42208a255eb120eb5205f21a6017b266c7b77f899231a454faa9bf0925e8d1b9",
    "Står du fast?": "830bc5284b7e7c7445ab840daad4b7e8a2a22a5fb8678b9f8dd1979f0f4e7082",
}

# Svaret 20.10 kl. 20:20: advarselen staar rett under pila til den ekte
# versjonen, uendret fra 22:32.
ADVARSELEN_MOT_DOWN_V = "**Skriv aldri `docker compose down -v`.** Det sletter kursene og vurderingene, og vurderingene kan ikke lages på nytt."

# Paa GitHub vises markdown i en pil bare med en tom linje etter </summary>
# og foer </details>. <summary> staar paa linja under <details>, paa én linje,
# uten markdown, som GitHub ikke viser der.
PIL = re.compile(r"^<details>\n<summary>([^\n]+)</summary>\n\n(.*?)\n\n</details>$", re.MULTILINE | re.DOTALL)


def _utenfor_pilene(tekst: str) -> str:
    """Teksten med hver pil tatt bort, slik den synes foer noe er åpnet. Fra
    3.5g kan en pil ha piler inni, saa </details> telles mot <details>."""
    synlig, dybde = [], 0
    for linje in tekst.split("\n"):
        if linje == "<details>":
            dybde += 1
        elif linje == "</details>":
            dybde -= 1
            # Gjennomgangen av 3.5g (BH9, ECH9): en </details> uten par.
            assert dybde >= 0, "</details> uten <details>"
        elif dybde == 0:
            synlig.append(linje)
    assert dybde == 0, "<details> uten </details>"
    return "\n".join(synlig)


def _seksjonen(tekst: str, overskrift: str) -> str:
    return tekst.split(f"\n## {overskrift}\n", 1)[1].split("\n## ", 1)[0]


def _fra_rota(maal: str) -> str:
    """Et lenkemaal i docs/installasjon.md slik det sto i README-en: stien
    regnet fra rota, og en lenke til README-en som et anker (story 3.5i)."""
    if maal.startswith(("http://", "https://", "mailto:", "#")):
        return maal
    import posixpath

    fil, skille, anker = maal.partition("#")
    sti = posixpath.normpath(posixpath.join("docs", fil)) + ("/" if fil.endswith("/") else "")
    # Gjennomgangen (ECH2): ../README.md uten anker er lenken til README-en.
    if sti == "README.md" and skille:
        return f"#{anker}"
    return sti + skille + anker


class TestReadmeBakPiler:
    """Story 3.3h (gruppens svar 20.10 kl. 10:14, 10:15, 10:18 og 10:19, og
    kl. 16:19): README-en er kortere å lese, med mer bak en pil, og
    docs/hjelp.md er et levende dokument."""

    def test_demoen_den_ekte_versjonen_dokumentlista_og_mappestrukturen_bak_hver_sin_pil(self):
        """Ville feilet hvis demoen, den ekte versjonen, dokumentlista eller
        mappestrukturen sto åpent, eller hvis overskriften til dokumentlista
        eller mappestrukturen sto inne i pila.

        Story 9.35 (gruppens mal 14.12 kl. 02:00, `ec26817d`): «Dokumentene» står
        synlig, uten pil, med linjene «Plan og krav:» og «Arbeidsprosess og
        kvalitet:». Mappestrukturen står fortsatt bak pila. «Velg versjon» lenker
        til tabellen under den nye overskriften (svarene 14:05–15:10, `bcc2f20f`).
        Ville feilet hvis «Dokumentene» fikk en pil igjen, en av linjene manglet,
        eller mappestrukturen sto åpent."""
        tekst = README.read_text(encoding="utf-8")
        synlig = _utenfor_pilene(tekst)
        # Story 3.5i: pilene staar i docs/installasjon.md, og ingenting av dem
        # synes der eller i README-en foer pila er åpnet.
        installasjonen = _installasjonen()
        synlig_i_installasjonen = _utenfor_pilene(installasjonen)
        for navn in PILENE:
            innhold = _pil(navn)
            assert innhold and innhold not in synlig and innhold not in synlig_i_installasjonen, navn
        for steg in ("**Start demoen.**", "**Hent en nøkkel.**"):
            assert steg in installasjonen and steg not in synlig and steg not in synlig_i_installasjonen, steg
        dokumentene = _seksjonen(tekst, "Dokumentene")
        assert "\n## Dokumentene\n" in synlig and dokumentene in synlig
        assert "<details>" not in dokumentene and "<summary>" not in dokumentene
        assert "\n**Plan og krav:** [Product Brief](" in dokumentene
        assert "\n**Arbeidsprosess og kvalitet:** [sprintstatus og story-spesifikasjoner](" in dokumentene
        assert "\n## Mappestruktur\n" in synlig
        seksjon = _seksjonen(tekst, "Mappestruktur").strip("\n").removesuffix("\n\n---")
        treff = PIL.fullmatch(seksjon)
        assert treff and treff.group(1) == "Mappene og filene i repoet", seksjon[:80]
        assert "[`src/`](src/)" not in synlig
        # «Velg vei» står rett etter de felles stegene og sier hvor forskjellen står.
        # Story 3.5g: i pila til Docker, ikke synlig. Story 3.5i (gruppens svar 08.11 kl.
        # 11:24, spoersmaal 2): lenken til tabellen i README-en.
        velg = (
            f"{VELG_VEI} Klikk på pila for den versjonen du vil prøve. [Tabellen «Forskjellen på den ekte "
            "versjonen og demoen»](../README.md#forskjellen-på-den-ekte-versjonen-og-demoen) i README-en viser "
            "forskjellen."
        )
        assert velg in dict(_pilene(installasjonen))["Med Docker Desktop"] and velg not in synlig_i_installasjonen

    def test_innholdet_i_pilene_er_det_samme_som_foer(self):
        """Gjennomgangen av 3.3h (ECH2, BH5): stegene, bildene og advarselen
        står uendret i pilene. Ville feilet hvis en setning i demoen, den
        ekte versjonen, dokumentlista eller mappestrukturen ble endret eller
        tatt bort, eller et steg ble flyttet til den andre pila. Avtrykket er
        sha256 av delen under overskriften på main foer grenen (013be41), for
        demoen uten linja om den ekte versjonen, som fikk lenken. Fra svaret
        20.10 kl. 20:20 står advarselen mot down -v rett under pila til den
        ekte versjonen, så den regnes med etter pila. Endres innholdet
        senere, settes avtrykket på nytt i samme commit."""
        import hashlib

        tekst = README.read_text(encoding="utf-8")
        innhold = {
            "Demoen": _pil("Demoen").rsplit("\n\n", 1)[0],
            "Den ekte versjonen": _pil("Den ekte versjonen") + "\n\n" + ADVARSELEN_MOT_DOWN_V,
            # Story 9.35: «Dokumentene» uten pil, og en strek under begge delene (mockupen 02:00).
            "Dokumentene": _seksjonen(tekst, "Dokumentene").strip("\n").removesuffix("\n\n---"),
            "Mappestruktur": PIL.fullmatch(
                _seksjonen(tekst, "Mappestruktur").strip("\n").removesuffix("\n\n---")
            ).group(2),
        }
        avtrykk = {navn: hashlib.sha256(del_.encode("utf-8")).hexdigest() for navn, del_ in innhold.items()}
        assert avtrykk == AVTRYKK_I_PILENE, avtrykk

    def test_det_som_er_flyttet_bak_pilene_er_det_samme_som_foer(self):
        """Story 3.5g: teksten er flyttet bak pilene, ikke skrevet om. Ville
        feilet hvis en setning, et steg, et bilde, en kommando eller et
        spørsmål i en av pilene ble endret eller tatt bort. Endres innholdet
        senere, settes avtrykket på nytt i samme commit."""
        import hashlib

        pilene = dict(_pilene(_installasjonen()))
        avtrykk = {navn: hashlib.sha256(pilene[navn].encode("utf-8")).hexdigest() for navn in AVTRYKK_I_KOM_I_GANG}
        assert avtrykk == AVTRYKK_I_KOM_I_GANG, avtrykk

    def test_de_felles_stegene_staar_ikke_bak_en_pil(self):
        """Ville feilet hvis de felles stegene 1–4, bildene eller avsnittet
        om å lime inn sto bak en pil.

        Story 3.5g (gruppens svar 26.10 kl. 23:00): de står samlet bak pila
        «Med Docker Desktop», og ingen av dem synes før den er åpnet. Navnet
        står, fordi kvalitetssikringen nevner testen (M1 i 3.3h). Ville
        feilet hvis et av stegene, et bilde eller avsnittet om å lime inn sto
        utenfor pila, eller pila hadde en annen pil inni."""
        # Story 3.5i: pila staar i docs/installasjon.md, med stien til bildene
        # fra docs/. Ingenting av den synes i README-en heller.
        synlig = _utenfor_pilene(_installasjonen()) + _kom_i_gang()
        docker = dict(_pilene(_installasjonen()))["Med Docker Desktop"]
        assert "<details>" not in docker
        assert '<summary><a name="med-docker-desktop"></a>Med Docker Desktop</summary>' in _installasjonen()
        for steg in STEGENE_FOER_3_3H[:4]:
            assert f"\n{steg}" in "\n" + docker and steg not in synlig, steg
        for bilde in BILDENE.values():
            assert f"](bilder/readme/{bilde})" in docker and bilde not in synlig, bilde
        for avsnitt in (KOPIERINGEN, VELG_VEI):
            assert avsnitt in docker and avsnitt not in synlig, avsnitt

    def test_ferdig_begynner_med_signalet(self):
        """Rådets funn 20.10: «Ferdig» manglet selve signalet. Ville feilet
        hvis det første punktet ikke nevnte de tre sjekkene trend, bevegelse
        og interesse, styrken for hver aksje hver børsdag og
        regelforklaringen på aksjesiden, eller hvis demolinja ikke sa «av de
        tre sjekkene». Ordene er de koden bruker: sjekkene i aksjedetalj.py og
        «Signalstyrke» og regelforklaringen på aksjesiden."""
        status = _seksjonen(README.read_text(encoding="utf-8"), "Status")
        ferdig = _statuslister(status)["Ferdig"]
        foerste = ferdig[0].lower()
        for ord_ in ("de tre sjekkene", "trend", "bevegelse", "interesse", "styrken for hver aksje", "hver børsdag"):
            assert ord_ in foerste, ord_
        assert "regelforklaringen på aksjesiden" in foerste
        assert any("demoen med alle 10 fargekombinasjonene av de tre sjekkene" in p for p in ferdig), ferdig
        aksjedetalj = (ROT / "src" / "aksjedetalj.py").read_text(encoding="utf-8")
        for navn in ("Trend", "Bevegelse", "Interesse"):
            assert f'"{navn}": f"' in aksjedetalj, navn
        mal = (ROT / "src" / "templates" / "aksje.html").read_text(encoding="utf-8")
        assert "Signalstyrke" in mal and "Regelforklaringen" in mal

    def test_pila_til_demoen_sier_at_den_er_uten_noekkel(self):
        """Svaret 19.10 kl. 14:46. Ville feilet hvis «anbefalt» falt ut av pila
        til demoen, eller kom i pila til den ekte versjonen. Story 3.5i: i
        docs/installasjon.md.

        Story 9.35 (gruppens svar 14.12 kl. 13:50 og 13:55, `f092764c`): anbefalingen
        er snudd, så testen het test_pila_til_demoen_sier_at_den_er_anbefalt_for_faglaerer_og_sensor
        til da. Pila til demoen heter «Demoen: uten nøkkel», og ingen av pilene
        sier «anbefal». Ville feilet hvis en av pilene fikk et annet navn eller
        anker, eller «anbefal» kom tilbake i en av dem."""
        tekst = _installasjonen()
        # Story 3.5g: «Står du fast?» har piler inni, så summary leses linje
        # for linje.
        pilene = {
            re.sub(ANKER_I_PIL, "", s): (re.search(ANKER_I_PIL, s) or [None, None])[1]
            for s in re.findall(r"^<summary>(.+)</summary>$", tekst, re.MULTILINE)
        }
        assert pilene.get("Demoen: uten nøkkel") == "demoen", pilene
        assert pilene.get("Den ekte versjonen: kurser fra EODHD, med egen nøkkel") == "den-ekte-versjonen", pilene
        assert not any("anbefal" in s.lower() for s in pilene), pilene
        assert "anbefal" not in _pil("Den ekte versjonen").lower()
        assert "anbefal" not in _pil("Demoen").lower()

    def test_under_tester_staar_kommandoene_og_lenken_synlig(self):
        """Ville feilet hvis uv sync, uv run pytest eller lenken til
        kvalitetssikringen sto bak en pil, eller installasjonen av uv sto
        åpent.

        Story 9.35 (gruppens svar 14.12 kl. 01:08–01:23, regel 13-tabellen i
        spesifikasjonen): «Tester» har ingen pil. Kommandoene og lenken til «Kjør
        testene selv» står synlig, og installasjonen av uv og punktene om oppsettet
        står bare i kvalitetssikringen. Ville feilet hvis noe av det sto i
        README-en igjen, eller manglet i kvalitetssikringen."""
        tester = _seksjonen(README.read_text(encoding="utf-8"), "Tester")
        synlig = _utenfor_pilene(tester)
        assert synlig == tester and "<details>" not in tester
        assert [b.strip() for _, b in _blokkene(synlig)] == ["uv sync\nuv run pytest"]
        assert "[Kvalitetssikringen](docs/kvalitetssikring.md#kjoer-testene)" in synlig
        assert tester.index("```\nuv sync\nuv run pytest\n```") < tester.index(
            "](docs/kvalitetssikring.md#kjoer-testene)"
        )
        kjoer = _kjoer_testene()
        oppsett = kjoer.split("**Oppsettet:**", 1)[1]
        for punkt in ("- Ingen nettkall:", "- `data/` røres ikke:", "- CI kjører", "- ruff kjøres før en commit:"):
            assert punkt in oppsett and punkt not in tester, punkt
        for innhold in (UV_WINDOWS, UV_MAC, "«The term 'uv' is not recognized»"):
            assert innhold in kjoer and innhold not in tester, innhold
        assert UV_PILA not in tester and OPPSETT_PILA not in tester and HOPPES_PILA not in tester

    def test_hvert_steg_hver_kommando_og_hver_lenke_fra_foer_finnes(self):
        """Ville feilet hvis et steg, en kommando eller en lenke fra
        README-en foer pilene falt ut, i pilene eller utenfor dem.

        Story 9.35: stegene for den ekte versjonen er gruppens nye tekst, med
        titlene i fet skrift (test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil),
        så de nummererte stegene er Docker-stegene i installasjonen. Kommandoene
        for uv og testene står i «Kjør testene selv» i kvalitetssikringen
        (01:08–01:23). Lenkene som er borte fra README-en, står i
        LENKENE_BORTE_ETTER_MALEN med grunnen, og der de står nå."""
        from collections import Counter

        # Story 3.5i: README-en og docs/installasjon.md etter hverandre, i den
        # rekkefoelgen delene sto, og lenkene i installasjonen regnet fra rota,
        # slik de sto i README-en.
        readme = README.read_text(encoding="utf-8")
        installasjonen = _installasjonen()
        kjoer = _kjoer_testene()
        tekst = readme + "\n" + installasjonen
        steg = []
        for linje in re.findall(r"^\d+\. .*$", tekst, re.MULTILINE):
            tittel = re.match(r"^(\d+\. \*\*[^*]+\*\*)", linje)
            steg.append(tittel.group(1) if tittel else linje)
        assert steg == list(STEGENE_FOER_3_3H), steg
        kommandoer = Counter(
            l.strip() for spraak, b in _blokkene(tekst + "\n" + kjoer) if not spraak for l in b.strip().splitlines()
        )
        assert not Counter(KOMMANDOENE_FOER_3_3H) - kommandoer, Counter(KOMMANDOENE_FOER_3_3H) - kommandoer
        # En lenke fra README-en til et anker i installasjonen gaar dit ankeret
        # i README-en sto.
        lenker = Counter(re.sub(r"^docs/installasjon\.md#", "#", m) for m in re.findall(r"\]\(([^)\s]+)\)", readme))
        lenker += Counter(_fra_rota(m) for m in re.findall(r"\]\(([^)\s]+)\)", installasjonen))
        # Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): bildene av appen lenkes fra
        # docs/appen/bilder.md, med stiene regnet fra rota som før.
        lenker += Counter(re.findall(r"\]\(([^)\s]+)\)", _bildesiden()))
        # Story 9.34 (gruppens svar 09.12 kl. 20:50): lenken til «Demoen» i installasjonen
        # er tatt ut av «Til faglærer»; avsnittet står fortsatt i installasjonen.
        borte = Counter({"#demoen": 1})
        assert "demoen" in _ankrene(installasjonen)
        borte += Counter(LENKENE_BORTE_ETTER_MALEN)
        assert Counter(LENKENE_FOER_3_3H) - lenker == borte, Counter(LENKENE_FOER_3_3H) - lenker
        # Det som er borte, står der LENKENE_BORTE_ETTER_MALEN sier.
        assert "](https://docs.astral.sh/uv/getting-started/installation/)" in kjoer
        kilder = (ROT / "docs" / "kilder-og-rettigheter.md").read_text(encoding="utf-8")
        assert "](docs/kilder-og-rettigheter.md)" in readme
        # E-posten til EODHD er lenket, og den til Euronext er nevnt med stien (åpent punkt i
        # spesifikasjonen: ingen lenke til den i README-en eller i dokumentene lenger).
        assert "](epost-til-eodhd.md)" in kilder and "`docs/epost-til-euronext.md`" in kilder
        assert "](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/)" in readme
        assert "](#kom-i-gang-nedlasting-og-installasjon)" in readme and '<a name="kom-i-gang"></a>' in readme
        assert "](docs/kvalitetssikring.md#kjoer-testene)" in readme
        # Ankrene lenkene går til, finnes én gang i fila de står i.
        for maal in LENKENE_FOER_3_3H:
            if maal.startswith("#"):
                antall = (_alle_ankrene(readme).count(maal[1:]), _alle_ankrene(installasjonen).count(maal[1:]))
                assert 1 in antall and max(antall) == 1, (maal, antall)

    def test_hjelpen_sier_klokkeslettet_fra_tidsgrensen_og_har_ingen_daterte_linjer(self):
        """Gruppens svar kl. 16:19: hjelpen rettes der teksten står, og
        historikken ligger i git. Ville feilet med en linje som begynner med
        *Rettet eller *Lagt til, eller hvis svaret om når man kan hente, sa
        en annen time enn TIDSGRENSE."""
        import fetch_prices

        hjelp = _hjelp()
        # Gjennomgangen av 3.3h (ECH5): også de andre formene repoet bruker.
        daterte = re.findall(
            r"^\s*[*_]+(?:Rettet|Lagt til|Avgjort|Presisert|Skrevet|Ferdig)\b.*$", hjelp, re.MULTILINE | re.IGNORECASE
        )
        assert not daterte, daterte
        grense = fetch_prices.TIDSGRENSE
        svar = hjelp.split("### Når kan jeg hente?\n\n", 1)[1].split("\n### ", 1)[0]
        assert svar.startswith(f"Hent etter kl. {grense.hour} og før midnatt på en børsdag.")
        timer = set(re.findall(r"\bkl\. (\d{1,2})\b(?![:.]\d)", svar))
        assert timer == {str(grense.hour)}, timer

    def test_markdown_inne_i_pilene_vises_riktig_paa_github(self):
        """Ville feilet hvis en pil i README-en eller docs/hjelp.md manglet
        den tomme linja etter </summary> eller foer </details>, hadde
        <summary> på flere linjer eller med markdown, lå inni en annen pil,
        eller hadde en boks som ikke var lukket.

        Story 3.5g (gruppens svar 26.10 kl. 23:00): «Står du fast?» står bak
        en pil, med pilene til spørsmålene inni. Det er den eneste pila som
        kan ha piler inni, og bare ett nivå. Ville feilet med en pil inni en
        annen pil et annet sted, eller to nivåer inni «Står du fast?»."""
        # Story 3.5i: og docs/installasjon.md, der «Står du fast?» staar nå.
        for navn, tekst in (
            ("README.md", README.read_text(encoding="utf-8")),
            ("docs/hjelp.md", _hjelp()),
            ("docs/installasjon.md", _installasjonen()),
        ):
            aapne = re.findall(r"<details\b", tekst)
            assert len(aapne) == tekst.count("</details>") == tekst.count("<summary>"), (navn, len(aapne))
            hele = []
            for summary, innhold in _pilene(tekst):
                hele.append((summary, innhold))
                if "<details" in innhold:
                    assert (navn, summary) == ("docs/installasjon.md", "Står du fast?"), (navn, summary)
                    indre = _pilene(innhold)
                    assert indre and all("<details" not in i for _, i in indre), summary
                    hele += indre
            assert len(hele) == len(aapne), (navn, len(hele), len(aapne))
            for summary, innhold in hele:
                assert not re.search(r"[*_`]|\]\(", re.sub(ANKER_I_PIL, "", summary)), (navn, summary)
                assert len(re.findall(r"^```", innhold, re.MULTILINE)) % 2 == 0, (navn, summary)
                # Fire mellomrom foran gjør en linje til kode på GitHub.
                assert not re.search(r"^ {4,}\S", _uten_bokser(innhold), re.MULTILINE), (navn, summary)
            # <details> og </details> står alene på linja.
            for linje in tekst.splitlines():
                if "details>" in linje:
                    assert linje in ("<details>", "</details>"), (navn, linje)


class TestReadmeEtterDemoen:
    """Story 3.3i: README-rettingen etter gruppens gjennomgang av demoen
    21.10 (U13 og U55 i docs/ux-logg.md)."""

    SPOERSMAALET = "Nettleseren sier at 127.0.0.1 nektet å koble til."

    def test_err_connection_refused_under_staar_du_fast(self):
        """U13: meldingen fra nettleseren står ordrett, så den kan søkes opp.
        Ville feilet hvis spørsmålet falt ut av «Står du fast?», eller
        meldingen falt ut av svaret i README-en eller i docs/hjelp.md."""
        svar = _detaljer(_faq())
        assert self.SPOERSMAALET in svar, list(svar)
        assert "`ERR_CONNECTION_REFUSED`" in svar[self.SPOERSMAALET]
        assert "«Serving on»" in svar[self.SPOERSMAALET]
        i_hjelp = _hjelp().split(f"### {self.SPOERSMAALET}\n\n", 1)[1].split("\n\n### ", 1)[0]
        assert "`ERR_CONNECTION_REFUSED`" in i_hjelp

    def test_tallene_20_og_16_stemmer_med_koden(self, tmp_path):
        """U55: kallene i døgnet og kallene per henting, slik README-en sier
        dem i pila til den ekte versjonen. 16 er kallene en henting gjør mot
        en falsk EODHD, og 20 er tallet øverst i fetch_prices.py, som med 16
        gir de kallene til nye forsøk som docs/hjelp.md sier. Ville feilet
        hvis README-en sa 15 kall per henting, eller et annet tall enn koden.

        Story 9.35 (gruppens svar 14.12 kl. 13:50 og 13:55, steg 1, `f092764c`):
        tallene står som i README-en, «16 av 20 kall med 15 aksjer og 4 til
        overs, 1 til overs med 18». Setningene er de nye, ordrett, og tallene
        regnes fortsatt av koden."""
        import fetch_prices as fp
        import valg
        from kursdata import AKSJEUNIVERS
        from test_ki_tekst import kjoer

        pila = re.sub(r"\s+", " ", _pil("Den ekte versjonen"))
        treff = re.search(r"gir (\d+) kall i døgnet og kurser ett år tilbake, og en henting bruker (\d+):", pila)
        assert treff, pila[:300]
        i_doegnet, per_henting = int(treff.group(1)), int(treff.group(2))
        assert "men appen bruker ikke flere kall av den grunn." in pila
        _, kall, _ = kjoer(tmp_path / "raa", tmp_path / "db" / "ose.db", None)
        assert per_henting == len(kall) == len(AKSJEUNIVERS) + 1
        assert i_doegnet == int(re.search(r"Gratisnivaaet gir (\d+) kall i doegnet", fp.__doc__).group(1))
        hjelp = re.sub(r"\s+", " ", _hjelp())
        til_overs, aksjer = map(int, re.search(r"altså (\d+) med de (\d+)", hjelp).groups())
        assert aksjer == len(AKSJEUNIVERS)
        assert f"Med {aksjer} aksjer brukes {per_henting} av {i_doegnet} kall, og {til_overs} er til overs." in pila
        med_taket = valg.TAK + 1
        assert f"Med «Følg en aksje» kan du følge opptil {valg.TAK}, og da bruker en henting {med_taket}." in pila
        # Rettet 2026-12-29 (story 8.59, AK3 i 8.57, D8): 19 kall står én gang. Var «Følger appen 18
        # aksjer, brukes 19, og 1 er til overs, unntatt første gang, da lista tar det.»
        assert (
            f"Med {valg.TAK} aksjer er {i_doegnet - med_taket} til overs, unntatt første gang, da lista tar det."
        ) in pila
        assert "Kallene som er til overs, går til nye forsøk samme kveld og til å måle omsetningen" in pila
        assert fp.kall_til_nye_forsoek(i_doegnet, i_doegnet, per_henting) == til_overs


class TestFemSpoersmaal:
    """Story 3.3j (gruppens svar 22.10 kl. 17:42): de to svarene om cd i
    steg 4 er ett spoersmaal, med begge meldingene ordrett, saa «Står du
    fast?» har fem spoersmaal. Grensen paa 5 staar i
    test_staar_du_fast_har_hoeyst_5_spoersmaal (gjennomgangen, BH5)."""

    MELDINGENE = ("«is not recognized as the name of a cmdlet»", "«Cannot find path … because it does not exist»")
    # Gjennomgangen (ECH2): uten anfoerselstegn, saa en gammel overskrift i
    # en annen form ogsaa fanges. «The term 'uv' is not recognized» er sitt eget.
    BARE_ORDENE = ("is not recognized as the name of a cmdlet", "Cannot find path")

    def test_begge_meldingene_i_samme_spoersmaal(self):
        """Ville feilet hvis en av meldingene falt ut av spoersmaalet (M2),
        sto i et eget spoersmaal, eller ikke hadde sitt svar under det."""
        svar = _detaljer(_faq())
        med = [s for s in svar if any(m in s for m in self.MELDINGENE)]
        assert med == [CD_SPOERSMAALET], med
        for melding in self.MELDINGENE:
            assert melding in CD_SPOERSMAALET, melding
            assert f"Kommer {melding}: " in svar[CD_SPOERSMAALET], melding

    def test_det_samme_spoersmaalet_i_hjelpen(self):
        """Ville feilet hvis docs/hjelp.md fortsatt hadde de to som hvert sitt
        spoersmaal, ogsaa i en annen form, det nye sto utenfor «Steg 4:
        mappa», eller et av svarene manglet under det (BH4, ECH2)."""
        steg4 = _hjelp().split("\n## Steg 4: mappa\n", 1)[1].split("\n## ", 1)[0]
        overskrifter = re.findall(r"^### (.+)$", _hjelp(), re.MULTILINE)
        med = [o for o in overskrifter if any(m in o for m in self.BARE_ORDENE)]
        assert med == [CD_SPOERSMAALET], med
        assert f"### {CD_SPOERSMAALET}\n" in steg4
        under = steg4.split(f"### {CD_SPOERSMAALET}\n\n", 1)[1].split("\n### ", 1)[0]
        for melding in self.MELDINGENE:
            assert f"Kommer {melding}: " in under, melding


def _velg_vei() -> list[tuple[str, str, str]]:
    """Punktene under «Velg vei etter hva du har» som (lenketekst, maal,
    resten av linja). Story 3.5i: i docs/installasjon.md, og maalet er
    ankeret der eller ../README.md# og ankeret i README-en."""
    del_ = _installasjonen().split("\n**Velg vei etter hva du har:**\n\n", 1)[1].split("\n\n", 1)[0]
    punkter = []
    for linje in del_.splitlines():
        treff = re.fullmatch(r"- \[([^\]]+)\]\(((?:\.\./README\.md)?#[^)]+)\)(.*)", linje)
        assert treff, linje
        punkter.append(treff.groups())
    return punkter


def _dobbeltklikket() -> str:
    """Delen «Den ekte versjonen (anbefalt)» i «Kom i gang», til den
    første pila. Het «Enklest: dobbeltklikk, uten Docker» til 3.5g, og «Enklest: dobbeltklikk (anbefalt)» til 14.12."""
    return _seksjon(DOBBELTKLIKKET)


def _ord(tekst: str) -> int:
    """Ordene slik leseren ser dem, med lenketeksten og uten adressen bak
    (svaret 13.10 kl. 23:50)."""
    return len(re.findall(r"\w+", re.sub(r"\]\([^)]*\)", "]", tekst)))


LINUX_LINJA = "**Linux:** bruk [Docker](#med-docker-desktop) eller [uv](#uten-docker-med-uv), under."
# Story 3.5i (spesifikasjonen, med svaret 08.11 kl. 11:24): linja om den
# ekte versjonen i README-en, med ankeret lenken i demoen gaar til. Story 3.7
# (tillegg 2, gruppens svar 12.11 kl. 16:41): to setninger om den lokale
# modellen, gratis standard som hentes første gang, minnet den er prøvd med
# (malinger.md §19), egen nøkkel, og at appen virker uten KI-tekst.
# Story 9.34: avsnittet om navnet, gruppens egne ord 09.12 kl. 21:56, ordrett.
NAVNET = (
    "Vi kalte appen OSE Signal fordi den viser signaler for aksjer på Oslo Børs. OSE står for Oslo Stock "
    "Exchange. Ordet «Signal» viser til de tre tingene vi sjekker for hver aksje: trend, bevegelse og "
    "interesse. Jo flere av sjekkene som gir utslag, desto sterkere blir signalet."
)
EKTE_LINJA = (
    '<a name="den-ekte-versjonen"></a>**Ekte kurser:** last ned ZIP-fila fra GitHub (Code → Download ZIP), '
    "pakk den ut og dobbeltklikk «Start den ekte versjonen» der, i stedet for «Start demoen». Den spør etter en gratis nøkkel fra EODHD første gang, og starter bare i en kopi fra "
    "ZIP-fila, ikke i en klon. "
    # Story 8.47: gruppens setning fra svaret 14.12 kl. 00:28, ordrett, med
    # lenken til «API-nøkler». «Feiler «Hent Gemma», prøv en gang til.» fra
    # 9.34 er borte, fordi neste start prøver igjen av seg selv.
    "Gemma hentes automatisk på Windows. På Mac virker appen uten KI-tekst, eller med en egen nøkkel til "
    "en KI-tjeneste (se [API-nøkler](#api-noekler)). Gemma er en gratis språkmodell som skriver KI-teksten "
    "på maskinen (prøvd med 15,7 GB minne). Mangler det plass, eller feiler hentingen, starter appen uten "
    "KI-tekst, og neste start prøver igjen. Docker, uv, Linux, hjelp når du står fast og mer for den som vil: "
    "[Installasjonen](docs/installasjon.md)."
)
# Story 9.34 (gjennomgangen, TH4): de fire avsnittene under «Til faglærer:»,
# gruppens tekst fra svaret 09.12 kl. 20:50 (godkjent kl. 00:22), ordrett. Første
# setning i «Den ekte versjonen» har ZIP-steget fra svaret kl. 21:20, steg 2.
TIL_FAGLAERER_AVSNITTENE = (
    "**Demoen:** dobbeltklikk «Start demoen» ([Enklest: dobbeltklikk](#enklest-dobbeltklikk-uten-docker)). "
    "Demoen har oppdiktede tall og trenger verken konto eller nøkkel. Første gang åpner omvisningen seg "
    "selv, og du finner den igjen under «Omvisning» øverst.",
    # Gruppens svar 10.12 kl. 11:40 (T4): «på Windows» i gruppens setning, så den stemmer på Mac.
    "**Den ekte versjonen:** last ned ZIP-fila fra GitHub (Code → Download ZIP), pakk den ut og dobbeltklikk "
    "«Start den ekte versjonen» der ([den ekte versjonen](#den-ekte-versjonen)). Den starter bare i en kopi "
    "fra ZIP-fila, ikke i en klon, og viser ekte kurser. Første gang trenger den en gratis nøkkel fra EODHD. "
    "Lag en gratis konto hos EODHD, kopier nøkkelen derfra og lim den inn når vinduet spør. KI-teksten "
    # Story 8.47: «henter», ikke «tilbyr å hente», fordi vinduet ikke spør.
    "skrives av Gemma, en gratis språkmodell som vinduet på Windows henter til maskinen første gang. Den "
    "trenger mye minne, og er prøvd med 15,7 GB. Du kan også bruke en egen nøkkel til en KI-tjeneste. Uten "
    "modell virker appen, men uten KI-tekst. Demoen har ferdige KI-tekster og trenger ingen modell.",
    # Story 8.47: vinduet lager snarveien uten å spørre.
    "**Snarvei:** på Windows lager vinduet første gang en snarvei på skrivebordet, «OSE "
    "Signal (demo)» for demoen og «OSE Signal» for den ekte. Begge kan ligge på samme maskin.",
    # Gruppens svar 10.12 kl. 11:40 (spørsmål A): lenken til demoen etter steg 1–4.
    "**Med Docker Desktop:** [steg 1–4](docs/installasjon.md#med-docker-desktop), så [demoen](docs/installasjon.md#demoen).",
)


class TestHovedveien:
    """Story 3.5f (gruppens svar 25.10 kl. 11:32 og innspillet kl. 11:26):
    dobbeltklikket er den anbefalte hovedveien og en egen del foerst i «Kom i
    gang», Docker den andre og uv i terminalen den tredje. Story 3.5g
    (gruppens svar 26.10 kl. 23:00): dobbeltklikket er fem korte nummererte
    steg, og resten står bak piler."""

    def test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil(self):
        """Story 3.5g: «Kom i gang» er én setning, overskriften med ankeret
        fra før, de fem stegene, linja om advarselen, linja om den ekte
        versjonen og linja om Linux (gruppens svar 27.10 kl. 06:09, a), og så
        pilene i rekkefølgen i instruksjonen.

        Story 3.5i, kontrollpunkt a) og c) (gruppens svar 07.11 kl. 23:26 og
        08.11 kl. 11:24): «Kom i gang» i README-en har bare overskriften med
        ankeret, stegene og linjene under. I docs/installasjon.md står
        anbefalingen først, så linja om Linux og pilene.

        Story 9.35 (gruppens tekst 14.12 kl. 14:05–15:10, `bcc2f20f`, og 14:35,
        `31809510`): «Kom i gang» har de fem overskriftene i
        OVERSKRIFTENE_I_KOM_I_GANG, ingen pil og ingen boks. Den ekte versjonen
        står først, med ankrene den-ekte-versjonen og enklest-dobbeltklikk-uten-docker
        rett over overskriften, «Før du starter» og seks steg med titlene ordrett.
        «API-nøkler» er en overskrift med ankeret api-noekler, som
        docs/innlevering.md lenker til. Linja «Ekte kurser:» (EKTE_LINJA) og
        lenkene til hjelpen fra linja om advarselen er erstattet av gruppens tekst.
        Ville feilet hvis en overskrift, et anker eller et steg manglet eller sto i
        en annen rekkefølge, noe av det som er flyttet sto igjen i README-en, eller
        installasjonen ikke begynte med anbefalingen og linja om Linux."""
        import app

        del_ = _kom_i_gang()
        readme = README.read_text(encoding="utf-8")
        installasjonen = _installasjonen()
        # a): ingen pil, ingen boks, og overskriftene fra gruppens tekst.
        assert "<details>" not in del_ and "<summary>" not in del_ and not _blokkene(del_), del_
        assert re.findall(r"^#{1,6} (.+)$", del_, re.MULTILINE) == list(OVERSKRIFTENE_I_KOM_I_GANG)
        assert (
            f'\n<a name="den-ekte-versjonen"></a>\n<a name="{DOBBELTKLIKK_ANKER}"></a>\n\n### {DOBBELTKLIKKET}\n'
            in del_
        )
        assert '\n<a name="api-noekler"></a>\n\n### API-nøkler\n' in del_
        ekte = del_.split(f"\n### {DOBBELTKLIKKET}\n", 1)[1].split("\n### ", 1)[0]
        assert ekte.lstrip("\n").startswith("**Før du starter**\n\n- Du trenger internettilgang.\n"), ekte[:120]
        stegene = re.findall(r"^\*\*(\d+\. [^*]+)\*\*$", ekte, re.MULTILINE)
        assert stegene == [
            "1. Last ned appen",
            "2. Pakk ut ZIP-filen",
            "3. Start installasjonen",
            "4. Hent din gratis API-nøkkel",
            "5. Vent mens installasjonen fullføres",
            "6. Avslutt og start appen på nytt",
        ], stegene
        steg = dict(zip(range(1, 7), re.split(r"^\*\*\d+\. [^*]+\*\*$", ekte, flags=re.MULTILINE)[1:], strict=True))
        assert f"[Trykk her for å laste ned OSE Signal]({ZIP_LENKEN})" in steg[1]
        assert "«Pakk ut alle»" in steg[2] and "`G74-lund-osen-main`" in steg[2]
        assert "`Start den ekte versjonen.cmd`" in steg[3] and "`Start den ekte versjonen.command`" in steg[3]
        assert "«Mer informasjon» og så «Kjør likevel»" in steg[3]
        assert "[dashbordet](https://eodhd.com/cp/dashboard)" in steg[4] and "«API token»" in steg[4]
        # Gruppens svar 14.12 kl. 23:26: lenken, eller adressen (start/snarvei.ps1 linje 98–100).
        assert "en lenke i installasjonsvinduet, eller adressen ose-signal.localhost:8000" in steg[5]
        assert "Lukk installasjonsvinduet for å stoppe appen." in steg[6]
        # Det som er flyttet, står ikke igjen noe sted i README-en.
        for flyttet in (
            *(f"<summary>{p}</summary>" for p in ("Du trenger", "Står du fast?", "Slik virker dobbeltklikket")),
            *(f"{p}</summary>" for p in PILENE_I_KOM_I_GANG),
            "### Mer for den som vil",
            LINUX_LINJA,
            "**Linux:**",
            "uv run python",
            "cp .env.example .env",
            "Vi anbefaler demoen",
            EKTE_LINJA,
            "**Ekte kurser:**",
        ):
            assert flyttet not in readme, flyttet
        # Story 9.34 (gruppens svar 09.12 kl. 20:50): «docker compose» står ikke i README-en,
        # men i installasjonen.
        med_docker = [linje for linje in readme.splitlines() if "docker compose" in linje]
        assert med_docker == [], med_docker
        assert "docker compose up --build demo" in installasjonen
        assert "docker compose --profile demo down" in installasjonen
        # c): ankeret EKTE_VERSJONEN_URL går til, én gang i README-en.
        assert app.EKTE_VERSJONEN_URL.endswith("/G74-lund-osen#den-ekte-versjonen")
        assert _alle_ankrene(readme).count("den-ekte-versjonen") == 1
        assert _alle_ankrene(readme).count("api-noekler") == 1
        # Installasjonen: anbefalingen og linja om Linux synlig, så pilene.
        overskrifter = re.findall(r"^### (.+)$", _utenfor_pilene(installasjonen), re.MULTILINE)
        assert overskrifter == ["Mer for den som vil"], overskrifter
        foer = installasjonen.split("\n<details>\n", 1)[0].strip("\n")
        foer_avsnitt = [a for a in foer.split("\n\n") if a.strip()]
        assert foer_avsnitt == [ANBEFALINGEN_I_INSTALLASJONEN, LINUX_LINJA], foer_avsnitt
        assert [s for s, _ in _pilene(installasjonen)][: len(PILENE_I_KOM_I_GANG)] == list(PILENE_I_KOM_I_GANG)
        assert not any("dobbeltklikk" in s.lower() for s in _detaljer(_seksjon("Mer for den som vil")))

    def test_tabellen_staar_uten_pil_foer_til_faglaerer(self):
        """Gruppens svar 28.10 kl. 11:19 og 11:23 (e): veiene står hver for
        seg, som i 3.5g, men tabellen «Demoen og den ekte versjonen» står
        uten pil under «Innhold», før «Til faglærer», så de to versjonene og
        hva som er laget, synes med en gang. Ville feilet hvis tabellen sto to
        ganger, manglet en rad, eller hvis lenken fra pila til Docker ikke gikk
        til den.

        Story 9.31 og 9.32 la tabellen bak en knapp etter «Til faglærer», med tre
        rader synlige.

        Story 9.35 (instruksjonen 14.12 kl. 00:15, «én tabell, 11 rader i fast
        rekkefølge», og svarene 14:05–15:10, `bcc2f20f`): navnet på testen står,
        men svarene 28.10, 03.12 og 04.12 er erstattet. Tabellen er én tabell uten
        knapp, under overskriften «Forskjellen på den ekte versjonen og demoen» i
        «Kom i gang», med den ekte versjonen i første kolonne og de elleve radene
        i rekkefølgen under. «Til faglærer» er tatt ut. Ville feilet hvis tabellen
        sto bak en knapp, sto to ganger, manglet en rad eller hadde en rad i en
        annen rekkefølge, eller lenken fra installasjonen ikke gikk til den."""
        tekst = README.read_text(encoding="utf-8")
        tabellen = _tabellen()
        rader = [l.split(" | ", 1)[0] for l in tabellen.splitlines() if l.startswith("| ")]
        assert rader == [
            "|",
            "| Kurser",
            "| Trenger",
            "| Klar",
            "| KI-tekst",
            "| Følg en aksje",
            "| Dagen",
            "| Notatene",
            "| Endringer i lista",
            "| Neste henting",
            "| Investorsiden",
            "| «Åpne eodhd.com»",
        ], rader
        assert tabellen.splitlines()[0] == "| | Den ekte versjonen | Demoen |"
        # Gjennomgangen etter cc7f587 (ECH2): uten skillelinja, eller med feil
        # antall kolonner, viser GitHub ikke tabellen som tabell.
        assert tabellen.splitlines()[1] == "|---|---|---|"
        assert all(l.count("|") == 4 for l in tabellen.splitlines()), tabellen
        synlig = _utenfor_pilene(tekst)
        assert tabellen in synlig and f"{TABELLOVERSKRIFTEN}\n\n{tabellen}" in tekst
        for rad in tabellen.splitlines()[2:]:
            assert tekst.count(rad) == 1, rad
        assert TABELLKNAPPEN not in tekst and "**Demoen og den ekte versjonen:**" not in tekst
        assert "Til faglærer:" not in tekst
        i = tekst.index(TABELLOVERSKRIFTEN)
        assert tekst.index("**Innhold:**") < tekst.index(f"\n{KOM_I_GANG}\n") < i < tekst.index("\n## Status\n")
        assert tekst.count("| | Den ekte versjonen | Demoen |") == 1
        # Story 3.5i: pilene staar i docs/installasjon.md, og lenken gaar til
        # tabellen i README-en.
        assert not any("| Klar |" in innhold for _, innhold in _pilene(_installasjonen()))
        assert "| Klar |" not in _installasjonen()
        anker = _anker(TABELLOVERSKRIFTEN[4:])
        assert f"](../README.md#{anker})" in dict(_pilene(_installasjonen()))["Med Docker Desktop"]
        assert _alle_ankrene(tekst).count(anker) == 1
        assert "demoen-og-den-ekte-versjonen" not in _alle_ankrene(tekst)

    def test_pila_og_tabellen_har_hvert_sitt_navn(self):
        """Story 3.5h (gruppens svar 29.10 kl. 19:36, b, BH7): pila under
        stegene heter «Velg vei: dobbeltklikk, Docker eller uv», og tabellen
        øverst beholder «Demoen og den ekte versjonen». Ville feilet hvis pila
        og tabellen fikk samme navn, pila het noe annet, eller lenken til
        tabellen brøt.

        Story 9.35 (svarene 14.12 kl. 14:05–15:10, `bcc2f20f`): tabellen heter
        «Forskjellen på den ekte versjonen og demoen», som overskriften over den."""
        tekst = README.read_text(encoding="utf-8")
        # Story 3.5i: pilene staar i docs/installasjon.md.
        installasjonen = _installasjonen()
        navnene = [navn for navn, _ in _pilene(installasjonen)]
        tabellnavnet = TABELLOVERSKRIFTEN[4:]
        assert navnene[0] == VELG_VEI_PIL == "Velg vei: dobbeltklikk, Docker eller uv", navnene
        assert tabellnavnet not in navnene and "Demoen og den ekte versjonen" not in navnene
        assert tekst.count(f"<summary>{tabellnavnet}</summary>") == 0
        assert tekst.count(f"\n{TABELLOVERSKRIFTEN}\n") == 1
        assert _alle_ankrene(tekst).count(_anker(tabellnavnet)) == 1
        assert f"[Tabellen «{tabellnavnet}»](../README.md#{_anker(tabellnavnet)})" in installasjonen
        # Pila begynner rett etter linja om Linux i docs/installasjon.md (gjennomgangen av
        # 3.5h, BH13, og 3.5i).
        assert f"<summary>{tabellnavnet}</summary>" not in installasjonen
        mellom = installasjonen.split(LINUX_LINJA, 1)[1].split(f"<summary>{VELG_VEI_PIL}</summary>", 1)[0]
        assert mellom.split() == ["<details>"], mellom

    def test_hvert_steg_under_staar_du_fast_sier_hvilken_vei(self):
        """Gruppens svar 27.10 kl. 06:09, b (ECH7 i triagen til 3.5g): hver
        henvisning til et steg under «Står du fast?» sier hvilken vei den
        gjelder, som «steg 4 med Docker», fordi dobbeltklikket også har
        nummererte steg. De samme svarene i docs/hjelp.md sier det samme.
        Ville feilet hvis et «steg» med tall under «Står du fast?», eller i
        svarene i hjelpen som står der også, ikke ble fulgt av «med Docker»,
        eller hvis det ikke var noen henvisninger å sjekke."""
        # Gjennomgangen etter cc7f587 (BH6, ECH3): også «Steg 4», tall med to
        # sifre og «steg 3 og 4» eller «steg 1–4».
        mønster = r"\b[Ss]teg (\d+)(?:\s*(?:–|og)\s*\d+)?\b( med Docker)?"
        faq = _faq()
        henvisninger = re.findall(mønster, faq)
        assert len(henvisninger) == 5, henvisninger
        assert all(med for _, med in henvisninger), henvisninger
        i_hjelp = dict(re.findall(r"^### ([^\n]+)\n\n(.*?)(?=\n\n### |\n\n## |\Z)", _hjelp(), re.MULTILINE | re.DOTALL))
        felles = [s for s in _detaljer(faq) if s in i_hjelp]
        # Gjennomgangen etter cc7f587 (ECH4): fire av de fem spørsmålene står
        # likt i hjelpen; det femte er det sammenslåtte (SAMMENSLAATT).
        assert len(felles) == 4, felles
        # Og svarene i hjelpen med en henvisning til et steg i Docker-veien
        # som ikke står under en overskrift «Steg N» (BH5, ECH6, VG).
        felles += [
            "«Cannot connect to the Docker daemon», «error during connect» eller «dockerDesktopLinuxEngine».",
            "«docker» er ikke gjenkjent, eller «command not found: docker».",
            "Mappa lar seg ikke dra inn i vinduet.",
            "«The term 'uv' is not recognized» eller «command not found: uv».",
            "Jeg lukket vinduet før jeg stoppet.",
        ]
        for sporsmaal in felles:
            assert sporsmaal in i_hjelp, sporsmaal
            for _, med in re.findall(mønster, i_hjelp[sporsmaal]):
                assert med, sporsmaal

    def test_linja_om_linux_lenker_til_docker_og_uv(self):
        """Gruppens svar 27.10 kl. 06:09, a (BH3 i triagen til 3.5g): en
        tredje kort linje under stegene, «Linux: bruk Docker eller uv,
        under.», med lenker til pilene for Docker og uv. Ville feilet hvis
        linja manglet, sto et annet sted enn rett etter linja om den ekte
        versjonen, sto bak en pil, eller lenket til et anker som ikke finnes.

        Story 3.5i: linja står i docs/installasjon.md, rett etter anbefalingen
        og før pilene, og ikke i README-en. Story 9.35 (gruppens svar 14.12 kl.
        13:50 og 13:55, `f092764c`): anbefalingen over er den nye, ordrett."""
        del_ = _installasjonen()
        foer = del_.split("\n<details>\n", 1)[0]
        assert foer.count(LINUX_LINJA) == 1 and del_.count(LINUX_LINJA) == 1
        assert LINUX_LINJA not in README.read_text(encoding="utf-8")
        assert not any(LINUX_LINJA in innhold for _, innhold in _pilene(del_))
        avsnitt = [a.strip() for a in foer.split("\n\n") if a.strip()]
        assert avsnitt[-2] == ANBEFALINGEN_I_INSTALLASJONEN and avsnitt[-1] == LINUX_LINJA
        assert re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", LINUX_LINJA) == "**Linux:** bruk Docker eller uv, under."
        lenkene = re.findall(r"\]\(#([^)]+)\)", LINUX_LINJA)
        assert lenkene == ["med-docker-desktop", "uten-docker-med-uv"]
        for maal in lenkene:
            assert f'<a name="{maal}"></a>' in del_, maal

    def test_resten_av_dobbeltklikket_staar_bak_pila(self):
        """Story 3.5g: teksten som sto under dobbeltklikket, står uendret i
        pila «Slik virker dobbeltklikket». Ville feilet hvis et av de fire
        punktene, advarselen, godkjenningen, vernet mot .git, nøkkelen eller
        skriptene med porten falt ut."""
        slik = _seksjon("Slik virker dobbeltklikket")
        assert slik.startswith("Docker trengs ikke, og du skriver ingen kommandoer.")
        punktene = [l for l in slik.split("\n\n") if l.startswith("- **")][0].splitlines()
        assert [re.match(r"- \*\*([^*]+)\*\*", l).group(1) for l in punktene] == [
            "Last ned koden",
            "Pakk ut.",
            "Finn de fire filene",
            "Dobbeltklikk «Start demoen».",
        ], punktene
        assert "«Code»" in punktene[0] and "«Download ZIP»" in punktene[0] and f"]({ZIP_LENKEN})" in punktene[0]
        assert "«Pakk ut alle»" in punktene[1] and "`G74-lund-osen-main`" in punktene[1]
        # Gjennomgangen av 3.5f (BH1, ECH1): den innerste mappa etter «Pakk ut alle».
        assert "`Start demoen` og `Start den ekte versjonen`" in punktene[2]
        assert "øverst i den innerste `G74-lund-osen-main`" in punktene[2]
        assert "ikke «Start demoen.command»" in punktene[2] and "Pakk ut først" in punktene[1]
        for setning in (
            "Når vinduet er åpent:",
            # Story 8.47: uten spørsmål om uv.
            "installerer vinduet den med den offisielle installasjonen fra astral.sh",
            "Stopp appen ved å lukke vinduet, eller med Ctrl+C.",
            "**Advarselen fra Windows.**",
            "**Godkjenningen på Mac.**",
            "**Den ekte versjonen** starter bare i en kopi fra «Download ZIP»",
            # Story 9.34 (gruppens svar 09.12 kl. 21:08, steg 2) og 8.47 (tillegget
            # 14.12 kl. 01:44): som vinduet, med boksen og dashbordet.
            "Den ekte versjonen spør etter nøkkelen fra EODHD første gang. Vinduet viser en boks med tre steg",
            # Story 3.5i: stien fra docs/installasjon.md.
            "Skriptene står i [`start/`](../start/)",
            "Den bruker port 8000, som Docker.",
        ):
            assert setning in slik, setning
        assert "<details>" not in slik

    def test_overskriftene_fra_foer_finnes(self):
        """Story 3.5g: hver overskrift som sto i «Kom i gang» før, står som
        overskrift eller som pil, og hvert anker lenkene bruker, finnes én
        gang. Ville feilet hvis en av dem falt ut, eller et anker ble borte
        eller sto to ganger.

        Story 3.5i: overskriftene og pilene står i README-en eller i
        docs/installasjon.md, og hvert anker står én gang i fila lenkene går
        til. Den-ekte-versjonen står i begge: på linja i README-en og i pila
        i installasjonen."""
        tekst = README.read_text(encoding="utf-8")
        installasjonen = INSTALLASJONEN.read_text(encoding="utf-8")
        del_ = _kom_i_gang() + _installasjonen()
        overskrifter = set(re.findall(r"^### (.+)$", del_, re.MULTILINE))
        pilene = {re.sub(ANKER_I_PIL, "", s) for s in re.findall(r"^<summary>(.+)</summary>$", del_, re.MULTILINE)}
        for gammel in ("Med Docker Desktop", "Står du fast?", "Mer for den som vil", "Uten Docker, med uv"):
            assert gammel in overskrifter | pilene, gammel
        assert DOBBELTKLIKKET in overskrifter
        i_readme, i_installasjonen = _alle_ankrene(tekst), _alle_ankrene(installasjonen)
        for anker in ("kom-i-gang", DOBBELTKLIKK_ANKER, "den-ekte-versjonen", "tester"):
            assert i_readme.count(anker) == 1, anker
        for anker in (
            "med-docker-desktop",
            "demoen",
            "den-ekte-versjonen",
            "uten-docker-med-uv",
            "står-du-fast",
            "slik-virker-dobbeltklikket",
            "mer-for-den-som-vil",
        ):
            assert i_installasjonen.count(anker) == 1, anker

    def test_velg_vei_lenker_rett_inn_i_rekkefoelgen(self):
        """Ville feilet hvis lista under tabellen manglet, en vei sto i en
        annen rekkefølge, eller en lenke gikk til et anker som ikke finnes
        eller finnes to ganger."""
        # Story 3.5g: lista står under tabellen i pila «Demoen og den ekte
        # versjonen», og «Du trenger» i pila etter. Svarene 28.10 kl. 11:19
        # og 11:23 (e): tabellen står øverst, og lista står i pila.
        topp = _seksjon(VELG_VEI_PIL)
        assert "| Klar |" not in topp and "**Velg vei etter hva du har:**" in topp
        assert "| Klar |" in _tabellen()
        assert _seksjon("Du trenger").startswith("**Du trenger**")
        punkter = _velg_vei()
        assert [t for t, _, _ in punkter] == [DOBBELTKLIKK_LENKE, "Med Docker Desktop", "Uten Docker, med uv"]
        # Story 3.5i: dobbeltklikket i README-en, og de to andre i
        # docs/installasjon.md, der lista står.
        assert [a for _, a, _ in punkter] == [
            "../README.md#enklest-dobbeltklikk-uten-docker",
            "#med-docker-desktop",
            "#uten-docker-med-uv",
        ]
        for _, maal, _ in punkter:
            fil, _, anker = maal.partition("#")
            tekst = README.read_text(encoding="utf-8") if fil else INSTALLASJONEN.read_text(encoding="utf-8")
            assert _alle_ankrene(tekst).count(anker) == 1, maal
        assert punkter[1][1] == "#" + _anker(punkter[1][0])
        assert punkter[0][2].startswith(" (anbefalt): ")
        # Story 3.5g: uv står ikke lenger under «Mer for den som vil».
        assert punkter[2][2].startswith(": kommandoene i et terminalvindu.")
        # Ankeret til uv står i pila.
        assert f"<summary>{UV_PIL}</summary>" in _installasjonen()

    def test_docker_veien_har_stegene_bildene_og_kommandoene(self):
        """Ville feilet hvis Docker-veien eller en kommando manglet i «Kom i
        gang», eller hvis «Velg vei» i Docker-delen ikke het «Velg versjon»."""
        # Story 3.5g: fra pila til Docker til pila til uv, med pilene til
        # demoen og den ekte versjonen og advarselen mot down -v imellom.
        start = '<summary><a name="med-docker-desktop"></a>Med Docker Desktop</summary>'
        # Story 3.5i: i docs/installasjon.md, med stien til bildene fra docs/.
        docker = _installasjonen().split(start, 1)[1].split(f"<summary>{UV_PIL}</summary>", 1)[0]
        assert [s for s, _ in _pilene(_installasjonen())][2:5] == list(PILENE_I_KOM_I_GANG[2:5])
        assert [int(n) for n in re.findall(r"^(\d+)\. ", docker, re.MULTILINE)] == [1, 2, 3, 4, 5, 6, 7, 5, 6, 7, 8, 9]
        for bilde in BILDENE.values():
            assert f"](bilder/readme/{bilde})" in docker, bilde
        assert KOPIERINGEN in docker and f"\n{VELG_VEI} Klikk på pila" in docker
        assert "**Velg vei.**" not in readme_og_installasjonen()
        assert '<a name="demoen"></a>' in docker and '<a name="den-ekte-versjonen"></a>' in docker
        kommandoene = [l.strip() for spraak, b in _blokkene(docker) if not spraak for l in b.splitlines()]
        assert kommandoene == [
            "docker compose up --build demo",
            "docker compose --profile demo down",
            "cp .env.example .env",
            "notepad .env",
            "open -e .env",
            "docker compose up --build",
            "docker compose run --rm hent",
            "docker compose down",
        ], kommandoene
        assert ADVARSELEN_MOT_DOWN_V in docker

    def test_zip_lenken_gaar_til_main_i_dette_repoet(self):
        """Ville feilet hvis den direkte lenken gikk til en annen gren eller
        et annet repo enn GitHub-siden README-en lenker til, eller ikke sto
        både i dobbeltklikket og i steg 2. Mappa GitHub pakker ut, heter
        repoet og grenen, G74-lund-osen-main, som stegene sier. Story 3.5i:
        README-en og docs/installasjon.md, i den rekkefølgen.

        Story 9.35 (svarene 14.12 kl. 14:05–15:10, `bcc2f20f`): lenken står også
        i steg 1 for demoen («samme ZIP-fil som over»), så fire ganger i alt."""
        tekst = readme_og_installasjonen()
        repoet = "https://github.com/IBE160-2026/G74-lund-osen"
        assert f"[GitHub-siden]({repoet})" in tekst
        assert f"{repoet}/actions/workflows/tester.yml" in tekst
        zip_lenker = re.findall(r"\]\((https://[^)]*\.zip)\)", tekst)
        # Story 3.5g: i steg 1 i dobbeltklikket, i pila «Slik virker
        # dobbeltklikket» og i steg 2 i Docker. Story 9.35: og i steg 1 for demoen.
        assert zip_lenker == [ZIP_LENKEN] * 4, zip_lenker
        assert ZIP_LENKEN == f"{repoet}/archive/refs/heads/main.zip"
        assert f"]({ZIP_LENKEN})" in _dobbeltklikket() and f"]({ZIP_LENKEN})" in _steg("Med Docker Desktop", 2)
        demoen = _kom_i_gang().split(f"\n### {OVERSKRIFTENE_I_KOM_I_GANG[1]}\n", 1)[1].split("\n### ", 1)[0]
        assert f"**1.** [Last ned appen]({ZIP_LENKEN}) (samme ZIP-fil som over)." in demoen
        assert f"]({ZIP_LENKEN})" in _seksjon("Slik virker dobbeltklikket")
        mappa = f"{repoet.rsplit('/', 1)[1]}-{ZIP_LENKEN.rsplit('/', 1)[1].removesuffix('.zip')}"
        assert mappa == "G74-lund-osen-main"
        assert f"`{mappa}`" in _dobbeltklikket() and f"`{mappa}`" in _steg("Med Docker Desktop", 2)

    def test_tabellen_og_du_trenger_sier_ikke_at_docker_trengs(self):
        """Ville feilet hvis raden «Trenger» eller «Du trenger» sa at Docker
        trengs, eller hvis «Du trenger» ikke sa at Docker trengs bare for
        Docker-veien.

        Story 9.35 (instruksjonen 14.12 kl. 00:15, svarene 14:05–15:10, `bcc2f20f`,
        og 8.47 avgjort som flettet kl. 18:35): raden «Trenger» er gruppens tekst
        med plassen 8.47 krever, ordrett, med den ekte versjonen først."""
        # Story 3.5g: tabellen og «Du trenger» står i hver sin pil. Svarene
        # 28.10 kl. 11:19 og 11:23 (e): tabellen står øverst, uten pil.
        topp = _tabellen()
        trenger = [l for l in topp.splitlines() if l.startswith("| Trenger |")]
        assert trenger == [
            "| Trenger | En gratis nøkkel fra EODHD, og 9,5 GB ledig, eller 15,3 GB hvis Ollama ikke er "
            "installert fra før, for KI-teksten på Windows | Ingen konto og ingen nøkkel |"
        ], trenger
        assert "docker" not in trenger[0].lower()
        du_trenger = [a for a in _seksjon("Du trenger").split("\n\n") if a.startswith("**Du trenger**")][0]
        # Gjennomgangen (BH3, ECH4): den ekte versjonen trenger en konto hos
        # EODHD, saa bare demoen er uten konto.
        assert "men verken git eller Docker, og demoen trenger ingen konto" in du_trenger
        assert "Bare Docker" not in du_trenger and "Med Docker trenger du Docker Desktop" in du_trenger

    def test_til_faglaerer_viser_foerst_til_dobbeltklikket_og_saa_til_docker(self):
        """Ville feilet hvis «Til faglærer» viste til Docker foer
        dobbeltklikket.

        Story 9.35 (00:21 og samlet1 01:23): «Til faglærer» er tatt ut, og «Kom i
        gang» viser veien i samme rekkefølge: den ekte versjonen med
        dobbeltklikket først (svarene 14:05–15:10 og 14:35), så demoen med
        dobbeltklikket, og lenken til installasjonen med Docker og uv etter begge.
        Ville feilet hvis Docker eller installasjonen kom før en av dem."""
        del_ = _kom_i_gang()
        assert "Til faglærer:" not in README.read_text(encoding="utf-8")
        docker = "**Docker, uv, Linux og hjelp når du står fast:** [Installasjonen](docs/installasjon.md)."
        assert del_.count(docker) == 1
        assert (
            del_.index(f'<a name="{DOBBELTKLIKK_ANKER}"></a>')
            < del_.index(f"\n### {DOBBELTKLIKKET}\n")
            < del_.index(f"\n### {OVERSKRIFTENE_I_KOM_I_GANG[1]}\n")
            < del_.index(docker)
        )

    def test_mappestrukturen_forklarer_alt_i_rota(self):
        """Ville feilet hvis en fil eller mappe i rota som git sporer, ikke
        sto i «Mappestruktur» med en forklaring. De fire startfilene står med
        navnet uten filendelsen, og .cmd og .command forklares. Uten git
        (ZIP-fila) hoppes testen over, fordi rota der også har det som ikke
        er sporet."""
        import pytest

        sporet = _git_sporet()
        if sporet is None:
            pytest.skip("ingen git her (for eksempel ZIP-fila som leveres)")
        rota = sorted({f.split("/", 1)[0] for f in sporet})
        del_ = README.read_text(encoding="utf-8").split("\n## Mappestruktur\n", 1)[1].split("\n## ", 1)[0]
        punkter = [l for l in del_.splitlines() if l.startswith("- ")]
        for punkt in punkter:
            assert " — " in punkt and punkt.split(" — ", 1)[1].strip(), punkt
        lenket = {maal.rstrip("/").split("/", 1)[0] for _, maal in re.findall(r"\[`([^`]+)`\]\(([^)]+)\)", del_)}
        startfilene = [f for f in rota if f.startswith("Start ")]
        assert sorted(startfilene) == [
            "Start demoen.cmd",
            "Start demoen.command",
            "Start den ekte versjonen.cmd",
            "Start den ekte versjonen.command",
        ]
        # Gjennomgangen (BH14, VG3): startfilene forklares i punktet om start/.
        start = [p for p in punkter if p.startswith("- [`start/`](start/)")]
        assert len(start) == 1, punkter
        for navn in startfilene:
            assert navn.rsplit(".", 1)[0] in start[0], navn
        assert "for Windows og Mac" in start[0]
        mangler = [f for f in rota if f not in startfilene and f not in lenket]
        assert not mangler, mangler
        for navn in ("CLAUDE.md", "pyproject.toml", "uv.lock"):
            assert f"[`{navn}`]({navn})" in del_, navn

    def test_hjelpen_har_dobbeltklikket_foerst(self):
        """Regel 19: docs/hjelp.md følger hovedveien. Ville feilet hvis
        dobbeltklikket sto etter Docker-stegene, lenken gikk til den gamle
        pila, eller «neste gang» bare nevnte Docker."""
        hjelp = _hjelp()
        deler = re.findall(r"^## (.+)$", hjelp, re.MULTILINE)
        assert deler[:2] == ["Start med dobbeltklikk", "Steg 1: Docker Desktop"], deler
        # Gjennomgangen (BH8, ECH3): svar for de vanligste feilene på hovedveien.
        dobbeltklikk = hjelp.split("\n## Start med dobbeltklikk\n", 1)[1].split("\n## ", 1)[0]
        for sporsmaal in (
            "Jeg finner ikke de fire filene.",
            "Vinduet lukkes med en gang.",
            "Det er to filer som heter «Start demoen».",
        ):
            assert f"### {sporsmaal}\n" in dobbeltklikk, sporsmaal
        assert "Dobbeltklikket står først, som i README-en." in hjelp
        assert "«Start med dobbeltklikk, uten Docker»" not in hjelp
        # Story 3.5g: avsnittet om advarselen står i pila «Slik virker
        # dobbeltklikket». Gjennomgangen (BH7, ECH1, VG2): lenken går til
        # ankeret i den pila, ikke til de fem stegene.
        # Story 3.5i: pila står i docs/installasjon.md.
        assert "«Slik virker dobbeltklikket» i [installasjonen](installasjon.md#slik-virker-dobbeltklikket)" in hjelp
        assert '<summary><a name="slik-virker-dobbeltklikket"></a>Slik virker dobbeltklikket</summary>' in (
            _installasjonen()
        )
        neste = hjelp.split("### Hvordan starter jeg neste gang?\n\n", 1)[1]
        assert neste.startswith("Med dobbeltklikket: ") and "\n\nMed Docker: " in neste


# «Kort fortalt» øverst i PRD-en, etter gruppens svar 27.10 kl. 00:08 og
# 28.10 kl. 11:30. Gjennomgangen kl. 20:44 (VG1, VG2, VG3).
PRD = ROT / "_bmad-output" / "planning-artifacts" / "prds" / "prd-G74-lund-osen-2026-09-20" / "prd.md"


def _kort_fortalt() -> str:
    tekst = PRD.read_text(encoding="utf-8")
    assert "\n## Kort fortalt\n" in tekst, "«Kort fortalt» mangler i PRD-en"
    return tekst.split("\n## Kort fortalt\n", 1)[1].split("\n---\n", 1)[0]


class TestKortFortalt:
    def test_staar_foer_dette_dokumentet_fastsetter(self):
        """Ville feilet hvis delen sto et annet sted enn rett etter linjene
        om emne og gruppe."""
        tekst = PRD.read_text(encoding="utf-8")
        assert (
            tekst.index("**Gruppe:**") < tekst.index("\n## Kort fortalt\n") < tekst.index("Dette dokumentet fastsetter")
        )

    def test_hoeyst_400_ord(self):
        """Ville feilet med mer enn 400 ord, telt som leseren ser dem (_ord)."""
        ord_ = _ord("Kort fortalt\n" + _kort_fortalt())
        assert ord_ <= 400, ord_

    def test_lenkene_peker_paa_overskrifter_som_finnes(self):
        """Ville feilet hvis en FR- eller NFR-overskrift fikk ny tittel, eller
        lenken til «Status» i README-en ble borte."""
        del_ = _kort_fortalt()
        egne = _ankrene(PRD.read_text(encoding="utf-8"))
        ankre = re.findall(r"\]\(#([^)\s]+)\)", del_)
        assert ankre, "ingen lenker til kravene"
        for anker in ankre:
            assert anker in egne, anker
            assert anker.startswith(("fr-", "nfr-")), anker
        assert "](../../../../README.md#status)" in del_
        assert "status" in _ankrene(README.read_text(encoding="utf-8"))


# Story 3.5i, kontrollpunkt e): delene som er flyttet til docs/installasjon.md,
# slik meldingene og kommentarene nevner dem. Begge stavemaatene, fordi
# .env.example skriver «noekkel».
FLYTTET = (
    "Den lokale modellen",
    "Egen nøkkel til Gemini, Anthropic eller OpenAI",
    "Egen noekkel til Gemini, Anthropic eller OpenAI",
    "Slik virker dobbeltklikket",
    "Hentingen hver kveld",
    "Står du fast?",
    "Mer for den som vil",
    "Bytte mellom demoen og den ekte versjonen",
    "Variablene i .env",
    "Med Docker Desktop",
    "Uten Docker, med uv",
    "Du trenger",
)
# Story 3.5i, kontrollpunkt f): antallet tester i filene som leste delene i
# README-en, på main før grenen (958c27a3), og testene 3.5i la til: tre i
# test_docker.py (153 før) og testen for d) i test_readme.py (2 før).
# Mutanten for f) overlevde med antallet fra før, fordi de nye testene dekket
# over en som ble borte. Gjennomgangen (BH6, ECH1, ECH5): navnene sjekkes i
# TESTENE_SOM_LESER_DELENE under, ikke bare antallet.
TESTENE_ETTER_3_5I = {
    # Story 9.35: tre er pensjonert fordi det de sjekket, er tatt ut av README-en etter en
    # instruksjon («Til faglærer», 00:21 og samlet1 01:23, og lenken til «Kort fortalt», malen
    # 02:00), og én er slått sammen med en annen (anbefalingen, 13:50 og 13:55). Tabellen
    # «Testene som er endret» i spesifikasjonen 9.35 har hver av dem. Var 156.
    "test_docker.py": 155,
    "test_dobbeltklikk.py": 38,
    "test_readme.py": 3,
    "test_ki_tekst.py": 43,
    "test_ki_tjenestene.py": 39,
    "test_kveldshenting.py": 20,
    "test_investorsidene_demo.py": 18,
    "test_app.py": 236,
    "test_demo.py": 74,
    "test_aksjesiden_8_20a.py": 34,
    "test_boersometeret_8_20b.py": 16,
}


# Gjennomgangen av 3.5i (BH6, ECH1, ECH5): testene som leser delene som er
# flyttet, med en av leserne under, ved byggingen. Ville en av dem blitt
# slettet, fått nytt navn eller sluttet å lese delene, feiler testen for f).
# Story 9.35 (gruppens svar 14.12 kl. 01:08–01:23): det som sto under «Tester», står i «Kjør
# testene selv» i kvalitetssikringen, så _kjoer_testene er en av leserne.
LESERNE = re.compile(
    r"\b(_?installasjonen|readme_og_installasjonen|_seksjon|_pil|_pilene|_steg|_faq|_kommandoene|"
    r"_delen_i_readme|_readme_avsnittet|_velg_vei|_dobbeltklikket|INSTALLASJONEN|_kjoer_testene)\b"
)
TESTENE_SOM_LESER_DELENE = {
    "test_docker.py": (
        "test_advarselen_mot_down_v_staar_synlig",
        "test_advarselen_om_down_v_og_basen",
        "test_bare_kommandoer_i_kom_i_gang",
        "test_begge_meldingene_i_samme_spoersmaal",
        "test_bildene_av_appen_staar_bare_i_knappen",
        "test_bildene_er_de_tre_fra_gjennomgangen_og_ci_merket",
        "test_de_felles_stegene_staar_ikke_bak_en_pil",
        "test_delen_om_den_lokale_modellen_sier_at_den_er_valgfri",
        "test_demoen_den_ekte_versjonen_dokumentlista_og_mappestrukturen_bak_hver_sin_pil",
        "test_demoen_foerst_og_zip_foer_kommandoene",
        "test_demoen_paa_dagtid_og_helgen_i_steg_8",
        "test_det_foerste_spoersmaalet_er_at_docker_ikke_kjoerer",
        "test_det_som_er_flyttet_bak_pilene_er_det_samme_som_foer",
        "test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil",
        "test_docker_foerst_og_uv_som_alternativ",
        "test_docker_veien_har_stegene_bildene_og_kommandoene",
        "test_dokumentene_og_mappestrukturen_lenker_til_installasjonen",
        "test_du_trenger_versjonene",
        "test_en_kommando_per_boks",
        "test_err_connection_refused_under_staar_du_fast",
        "test_forklaringen_i_tester_staar_bak_en_knapp",
        "test_henvisningene_og_proevetabellen",
        "test_hjelpen_har_dobbeltklikket_foerst",
        "test_hvert_steg_hver_kommando_og_hver_lenke_fra_foer_finnes",
        "test_hvert_steg_under_staar_du_fast_sier_hvilken_vei",
        "test_hvert_tema_staar_i_readme_eller_hjelp",
        "test_ingen_bokser_testene_ikke_ser",
        "test_ingen_kommentar_paa_kommandolinjene",
        "test_innholdet_i_pilene_er_det_samme_som_foer",
        "test_installasjonen_av_uv_staar_foer_uv_sync",
        "test_interesse_handelsvolum_oeverst",
        "test_knappen_staar_rett_under_beskrivelsen_og_er_lukket",
        # Story 9.35: nytt navn, og sjekkene fra test_ingen_anbefalt_ved_den_ekte_versjonen,
        # som er pensjonert (gruppens svar 14.12 kl. 13:50 og 13:55).
        "test_kom_i_gang_anbefaler_den_ekte_versjonen",
        "test_kommandoene_er_de_samme_som_i_koden_og_compose",
        "test_kopieringen_forklares_en_gang_og_hvert_steg_sier_hvor",
        "test_lenken_til_staar_du_fast_sier_lenger_ned",
        "test_lenkene_virker",
        "test_like_spoersmaal_har_samme_svar",
        "test_linja_om_linux_lenker_til_docker_og_uv",
        "test_linja_som_viser_at_appen_er_klar",
        "test_markdown_inne_i_pilene_vises_riktig_paa_github",
        "test_meldingene_og_kommentarene_viser_til_installasjonen",
        "test_mer_for_den_som_vil_er_lukket",
        "test_merket_i_demoen_er_det_samme_som_i_malene",
        "test_overskriftene_fra_foer_finnes",
        "test_pila_og_tabellen_har_hvert_sitt_navn",
        # Story 9.35: nytt navn (gruppens svar 14.12 kl. 13:50 og 13:55).
        "test_pila_til_demoen_sier_at_den_er_uten_noekkel",
        "test_porten_er_den_samme_overalt_og_ikke_5000",
        "test_raadet_om_tidspunkt_uten_flagget",
        "test_readme_lover_0_kall_bare_naar_basen_har_kursene",
        "test_readme_proeven_har_hver_kommando",
        "test_resten_av_dobbeltklikket_staar_bak_pila",
        "test_siden_lastes_paa_nytt_etter_hentingen",
        "test_spoersmaalene_som_ble_tatt_ut_staar_i_hjelp",
        "test_staar_du_fast_har_hoeyst_5_spoersmaal",
        "test_standardene_i_tabellen_er_de_i_koden",
        "test_status_uten_storynumre_og_uten_kommando",
        "test_steg_4_mappa_ikke_zip_fila",
        "test_stegene_er_nummerert_og_har_hoeyst_65_ord",
        "test_stegene_nevner_powershell_og_terminal",
        "test_stopp_i_begge_versjonene",
        "test_stoppkommandoen_for_demoen",
        "test_svarene_beholdt_innholdet",
        "test_svaret_om_cannot_find_path",
        "test_svaret_om_mellomrommet_etter_cd",
        "test_tabellen_nevner_begge_og_hvilken_som_er_anbefalt",
        "test_tabellen_og_du_trenger_sier_ikke_at_docker_trengs",
        "test_tabellen_staar_uten_pil_foer_til_faglaerer",
        "test_tallene_20_og_16_stemmer_med_koden",
        "test_teksten_under_hvert_bilde",
        "test_testene_leser_delene_i_installasjonen_og_ingen_er_borte",
        "test_testene_uten_docker",
        "test_tjenestene_i_readme_finnes_i_compose",
        "test_under_tester_staar_kommandoene_og_lenken_synlig",
        "test_uv_delen_er_to_nummererte_lister",
        "test_uv_med_demo_flagget_som_appen_leser",
        "test_variablene_i_tabellen_er_de_i_env_example",
        "test_velg_vei_lenker_rett_inn_i_rekkefoelgen",
        "test_zip_fila_maa_pakkes_ut",
        "test_zip_lenken_gaar_til_main_i_dette_repoet",
    ),
    "test_dobbeltklikk.py": (
        "test_readme_og_hjelpen_har_advarselen_og_godkjenningen",
        "test_skriptene_bruker_kommandoene_i_readme",
        # Story 8.47: het test_spoer_foer_uv_installeres til vinduet sluttet å
        # spørre (gruppens svar 13.12 kl. 21:55), i 6bfa9e85.
        "test_uv_installeres_med_den_offisielle_installasjonen",
        "test_start_ps1_stopper_den_ekte_versjonen_i_en_mappe_med_git",
        "test_vinduet_sier_hvor_noekkelen_staar_og_hvordan_den_limes_inn",
        "test_webserveren_har_8_traader_i_skriptene_readme_og_dockerfile",
    ),
    "test_readme.py": (
        "test_hver_lenke_i_readme_og_installasjonen_gaar_til_en_fil_og_et_anker_som_finnes",
        "test_readme_sier_hva_man_gjoer_med_en_konto_fra_foer",
    ),
    "test_ki_tjenestene.py": (
        "test_modellene",
        "test_readme_sier_det_instruksjonen_krever",
    ),
    "test_kveldshenting.py": ("test_readme_og_hjelpen_sier_hva_jobben_gjoer_loggen_og_hvordan_den_slaas_av",),
    "test_investorsidene_demo.py": ("test_hjelpen_sier_det_samme_som_sidene",),
    "test_app.py": ("test_kommandoen_paa_den_tomme_siden_staar_i_readme",),
    "test_demo.py": ("test_lenken_gaar_til_ankeret_i_readme",),
    "test_aksjesiden_8_20a.py": ("test_de_gamle_ordene_staar_ikke_igjen",),
}


def _uten_kommentartegn(tekst: str) -> str:
    """Teksten med kommentartegnene i starten av linjene tatt bort og
    mellomrommene samlet, så en setning over flere kommentarlinjer leses som
    én."""
    return re.sub(r"\s+", " ", re.sub(r"(?m)^\s*#\s?", "", tekst))


class TestInstallasjonen:
    """Story 3.5i (gruppens svar 07.11 kl. 23:26 og 08.11 kl. 11:24): resten
    av «Kom i gang» står i docs/installasjon.md, og det som viser til delene,
    viser dit."""

    def test_meldingene_og_kommentarene_viser_til_installasjonen(self):
        """Kontrollpunkt e). Ville feilet hvis en melding i src/ki_tekst.py,
        en kommentar i .env.example eller en lenke eller setning i
        docs/hjelp.md eller README-en fortsatt sa «i README-en» om en del som
        er flyttet, eller lenket til den i README-en."""
        import ki_tekst

        filene = {
            "src/ki_tekst.py": (ROT / "src" / "ki_tekst.py").read_text(encoding="utf-8"),
            ".env.example": (ROT / ".env.example").read_text(encoding="utf-8"),
            "docs/hjelp.md": _hjelp(),
            "README.md": README.read_text(encoding="utf-8"),
        }
        for navn, tekst in filene.items():
            setninger = re.split(r"(?<=[.!?])\s", _uten_kommentartegn(tekst))
            for del_ in FLYTTET:
                for setning in setninger:
                    if f"«{del_}»" in setning:
                        assert "README-en" not in setning.split(f"«{del_}»", 1)[1], (navn, setning)
        # Meldingene brukeren ser, etter hver grunn, og kommentarene i .env.example.
        for grunn, del_ in (
            ("OSE_KI_GEMINI_NOKKEL mangler", "Egen nøkkel til Gemini, Anthropic eller OpenAI"),
            ("modellen gemma4:e4b er ikke hentet", "Den lokale modellen"),
            ("Ollama svarer ikke", "Den lokale modellen"),
        ):
            assert ki_tekst._hva_naa(grunn).endswith(f"se «{del_}» i docs/installasjon.md"), grunn
        env = _uten_kommentartegn(filene[".env.example"])
        assert "se «Den lokale modellen» i docs/installasjon.md." in env
        assert "se «Egen noekkel til Gemini, Anthropic eller OpenAI» i docs/installasjon.md." in env
        # Lenkene i hjelpen til delene som er flyttet, går til installasjonen.
        hjelp = filene["docs/hjelp.md"]
        for anker in ("slik-virker-dobbeltklikket", "hentingen-hver-kveld"):
            assert f"](installasjon.md#{anker})" in hjelp and f"](../README.md#{anker})" not in hjelp, anker
        assert "](../README.md#" in hjelp and all(
            a in _ankrene(filene["README.md"]) for a in re.findall(r"\]\(\.\./README\.md#([^)]+)\)", hjelp)
        )

    def test_testene_leser_delene_i_installasjonen_og_ingen_er_borte(self):
        """Kontrollpunkt f). Ville feilet hvis en test i filene som leste
        delene i README-en, bare ble slettet, eller hvis leserne testene
        bruker, ga tom tekst eller mindre enn før, så kravene ble oppfylt
        uten å sjekke noe."""
        import ast

        for fil, foer in TESTENE_ETTER_3_5I.items():
            antall = len(
                re.findall(r"^\s*def test_\w+", (ROT / "tests" / fil).read_text(encoding="utf-8"), re.MULTILINE)
            )
            assert antall >= foer, (fil, antall, foer)
        # Hver test som leste delene, finnes og leser dem fortsatt.
        for fil, navnene in TESTENE_SOM_LESER_DELENE.items():
            kilde = (ROT / "tests" / fil).read_text(encoding="utf-8")
            funksjonene = {
                n.name: ast.get_source_segment(kilde, n)
                for n in ast.walk(ast.parse(kilde))
                if isinstance(n, ast.FunctionDef)
            }
            for navn in navnene:
                assert navn in funksjonene, (fil, navn)
                assert LESERNE.search(funksjonene[navn]), (fil, navn)
        # Kommandoene i «Kom i gang» er de samme som før, utenom de to i
        # «Tester» og installasjonen av uv der.
        tester = {"uv run pytest", UV_WINDOWS, UV_MAC}
        assert set(KOMMANDOENE_FOER_3_3H) - tester <= set(_kommandoene()), set(KOMMANDOENE_FOER_3_3H) - set(
            _kommandoene()
        )
        assert not tester & set(_kommandoene())
        # Hver pil og hvert steg leses der det står, og er ikke tomt.
        for pil in PILENE_I_KOM_I_GANG:
            assert _seksjon(pil).strip(), pil
        for seksjon, numre in SEKSJONENE.items():
            for n in numre:
                assert _steg(seksjon, n).strip(), (seksjon, n)
        assert len(_detaljer(_faq())) == 5
        assert _detaljer(_seksjon("Mer for den som vil"))
        # Leserne i de andre filene.
        from test_dobbeltklikk import _delen_i_readme
        from test_ki_tjenestene import _readme_avsnittet

        # Story 9.35 (svarene 14.12 kl. 14:05–15:10, `bcc2f20f`): stegene for den ekte versjonen
        # har titlene i fet skrift, som «**1. Last ned appen**».
        assert "**Advarselen fra Windows.**" in _delen_i_readme() and "**1. Last ned appen**" in _delen_i_readme()
        assert "`OSE_KI_GEMINI_NOKKEL`" in _readme_avsnittet()

    def test_dokumentene_og_mappestrukturen_lenker_til_installasjonen(self):
        """Kontrollpunkt g) og regel 4 og 19. Ville feilet hvis
        docs/installasjon.md manglet i «Dokumentene» eller «Mappestruktur»,
        eller fila manglet frontmatteren som docs/hjelp.md har, med status
        aktiv, fordi den er levende (gruppens svar 08.11 kl. 11:24)."""
        readme = README.read_text(encoding="utf-8")
        dokumentene = _seksjonen(readme, "Dokumentene")
        # Story 9.35 (gruppens mal 14.12 kl. 02:00, `ec26817d`): i linja «Plan og krav».
        plan = [l for l in dokumentene.splitlines() if l.startswith("**Plan og krav:** ")]
        assert len(plan) == 1 and " · [installasjonen](docs/installasjon.md) · " in plan[0], dokumentene
        mappestruktur = _seksjonen(readme, "Mappestruktur")
        docs = next(l for l in mappestruktur.splitlines() if l.startswith("- [`docs/`](docs/)"))
        assert "[`docs/installasjon.md`](docs/installasjon.md)" in docs
        bildene = next(l for l in mappestruktur.splitlines() if l.startswith("- [`docs/bilder/readme/`]"))
        assert "skjermbildene i [`docs/installasjon.md`](docs/installasjon.md)" in bildene
        topp = INSTALLASJONEN.read_text(encoding="utf-8").split("---\n", 2)[1]
        for felt in ('title: "Installasjonen"', "status: aktiv", "created: 2026-11-08"):
            assert felt in topp, felt
        # Gjennomgangen (BH4): fila er levende, så updated låses ikke til en dag,
        # bare formen fra `date +%Y-%m-%dT%H:%M` (regel 4), og ikke før created.
        updated = re.search(r"^updated: (\d{4}-\d{2}-\d{2})T\d{2}:\d{2}$", topp, re.MULTILINE)
        assert updated and updated.group(1) >= "2026-11-08", topp
        # Regel 19 i CLAUDE.md sier at fila er levende.
        claude = re.sub(r"\s+", " ", (ROT / "CLAUDE.md").read_text(encoding="utf-8"))
        assert "`docs/installasjon.md`, med installasjonen som er flyttet fra «Kom i gang», er levende" in claude
