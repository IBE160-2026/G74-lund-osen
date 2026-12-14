"""Story 3.7: snarveien spør før nettleseren åpnes (svaret 11.11 kl. 22:07),
KI-teksten står på (tillegg 1), og Gemma eller egen nøkkel første gang
(tillegg 2 og 3). Spesifikasjonen er spec-3-7-snarveien-spoer-foer-nettleseren.md.

Story 8.47 (gruppens svar 13.12 kl. 21:55 og 14.12 kl. 00:12): vinduet spør
ikke lenger, verken om snarveien eller om KI-teksten. Testene for det står i
test_installasjonen_uten_hjelp_8_47.py. Her står det som gjelder fortsatt:
KI-teksten på i .env.example, demoen, stedene vinduet og siden viser til, og
lenkefargen. Ingenting installeres, og ingen kall går ut (AD-8).
"""

import os
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import pytest

import app as app_modul
import demo
from ki_tekst import velg_modell
from lagring_sqlite import demo_sti
from test_ki_tekst import SjekketModell, kjoer, radene, stier  # noqa: F401 (stier er en fixture)

ROT = Path(__file__).resolve().parent.parent
START = ROT / "start"
POWERSHELL = shutil.which("powershell")


def _miljoe(miljoe: dict[str, str | None]) -> dict[str, str]:
    """os.environ med miljoe over. None tar variabelen bort, for eksempel
    OSE_KI_TJENESTE=av fra conftest.py, som ellers går foran .env."""
    ut = dict(os.environ)
    for navn, verdi in miljoe.items():
        if verdi is None:
            ut.pop(navn, None)
        else:
            ut[navn] = verdi
    return ut


def _ps(skript: str, miljoe: dict[str, str | None], inn: str | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [POWERSHELL, "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", skript],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=_miljoe(miljoe),
        input=inn,
        timeout=60,
    )


def _rot(tmp_path) -> tuple[Path, Path]:
    rot = tmp_path / "rot"
    (rot / "src" / "static").mkdir(parents=True, exist_ok=True)
    (rot / "src" / "static" / "ikon.ico").write_bytes(b"")
    for fil in ("Start den ekte versjonen.cmd", "Start demoen.cmd"):
        (rot / fil).write_text("@echo off\n", encoding="utf-8")
    skrivebord = tmp_path / "skrivebord"
    skrivebord.mkdir(exist_ok=True)
    return rot, skrivebord


class TestKITekstenStaarPaa:
    """Del B (tillegg 1): lokal i .env.example, og en tydelig linje uten modell."""

    def test_env_example_har_lokal(self):
        """Ville feilet hvis .env.example fortsatt hadde av, eller hadde
        variabelen to ganger."""
        eksempel = (ROT / ".env.example").read_text(encoding="utf-8")
        assert re.findall(r"^OSE_KI_TJENESTE=(.*)$", eksempel, re.MULTILINE) == ["lokal"]

    @pytest.mark.skipif(os.name != "nt" or POWERSHELL is None, reason="linja i start.ps1 kjøres med PowerShell")
    def test_ny_env_fra_startskriptet_har_lokal_og_en_gammel_endres_ikke(self, tmp_path):
        """Ville feilet hvis en ny .env fra start.ps1 ikke fikk lokal, eller en
        .env som fantes fra før, ble endret. Linja kjøres slik den står i skriptet."""
        tekst = (START / "start.ps1").read_text(encoding="utf-8-sig")
        linja = next(l.strip() for l in tekst.splitlines() if "Copy-Item -LiteralPath '.env.example'" in l)
        ny = tmp_path / "ny"
        gammel = tmp_path / "gammel"
        for mappe in (ny, gammel):
            mappe.mkdir()
            shutil.copy(ROT / ".env.example", mappe / ".env.example")
        innhold = b"EODHD_API_KEY=x\r\nOSE_KI_TJENESTE=av\r\n"
        (gammel / ".env").write_bytes(innhold)
        for mappe in (ny, gammel):
            ut = _ps(f"Set-Location -LiteralPath '{mappe}'; {linja}", {})
            assert ut.returncode == 0, ut.stderr
        assert re.search(r"^OSE_KI_TJENESTE=lokal\r?$", (ny / ".env").read_text(encoding="utf-8"), re.MULTILINE)
        assert (gammel / ".env").read_bytes() == innhold

    def test_start_sh_kopierer_den_samme_fila(self):
        """Ville feilet hvis Mac fikk en ny .env fra en annen fil enn .env.example."""
        assert "[ -f .env ] || cp .env.example .env" in (START / "start.sh").read_text(encoding="utf-8")

    def test_lokal_gir_ollama_uten_kall(self):
        """Ville feilet hvis lokal ikke ga den lokale modellen, eller sjekket den
        med et kall allerede da modellen ble valgt."""
        modell = velg_modell({"OSE_KI_TJENESTE": "lokal"}, skriv=lambda _: None)
        assert modell is not None and modell.tjeneste == "lokal"

    def test_hentingen_uten_ollama_fortsetter_med_linja(self, stier):  # noqa: F811
        """Ville feilet hvis hentingen stoppet uten Ollama, skrev KI-tekst, eller
        ikke sa i én linje at teksten ikke lages, hvorfor og hvor i
        docs/installasjon.md det står hvordan den slås på."""
        raa, base = stier
        modell = SjekketModell("Ollama svarer ikke (kjører den?)")
        kode, kall, ut = kjoer(raa, base, modell)
        assert kode == 0 and modell.kall == 0 and len(kall) == 16
        assert all(r is None for r in radene(base).values())
        linja = next(l for l in ut.splitlines() if l.startswith("Ingen KI-tekst for børsdagen"))
        assert "Ollama svarer ikke" in linja
        assert "Start Ollama, eller installer den, se «Den lokale modellen» i docs/installasjon.md" in linja


@pytest.fixture(scope="module")
def demomal(tmp_path_factory):
    sti = tmp_path_factory.mktemp("demomal") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    return sti


class TestDemoen:
    """Linja om modellen står bare i den ekte versjonen. Den ekte versjonen
    prøves i test_ki_visning.py og test_ki_dagen.py."""

    def test_demoen_viser_ikke_linja(self, demomal, monkeypatch):
        """Ville feilet hvis demoen sa at maskinen trenger en modell, eller lenket
        til installasjonen fra KI-teksten."""
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc))
        sti = demo_sti()
        sti.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(demomal, sti)
        monkeypatch.setenv(app_modul.I_DEMO, "1")
        monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
        klient = app_modul.app.test_client()
        sider = ["/", "/aksje/BRFE"]
        html = klient.get("/aksje/BRFE").get_data(as_text=True)
        sider += sorted(set(re.findall(r'href="(/aksje/BRFE\?dag=[\d-]+)"', html)))[:2]
        for adresse in sider:
            side = klient.get(adresse).get_data(as_text=True)
            assert "på en maskin med en språkmodell" not in side, adresse
            assert app_modul.KI_TEKSTEN_URL not in side, adresse


class TestKodenOgDokumentene:
    """Fra gjennomgangen 12.11 (VG10, VG11, VG15). Testene for spørsmålene,
    fristen og menyen er tatt bort i story 8.47, der vinduet ikke lenger
    spør (tests/test_installasjonen_uten_hjelp_8_47.py)."""

    def test_modellen_og_adressen_er_de_i_koden(self):
        """VG10. Ville feilet hvis vinduet spurte etter en annen modell eller
        adresse enn hentingen og kveldsjobben bruker."""
        from ki_lokal import MODELL, STANDARD_URL

        tekst = (START / "ki-modell.ps1").read_text(encoding="utf-8-sig")
        # Story 8.47, T1 (gruppens svar 14.12, «velg 1. Egen port»): vinduet
        # starter sin egen Ollama på 11435 og skriver adressen i .env, så
        # hentingen spør den samme. Maskinen er den samme, porten ikke.
        egen = STANDARD_URL.rsplit(":", 1)[0] + ":11435"
        assert f"$KiModell = '{MODELL}'" in tekst and f"$KiStandardUrl = '{egen}'" in tekst
        assert f"$Modell = '{MODELL}'" in (START / "kveldshenting.ps1").read_text(encoding="utf-8-sig")

    def test_stedene_vinduet_og_siden_viser_til_finnes(self):
        """VG11, ECH10. Ville feilet hvis ankeret ki-teksten eller delene som
        siden viser til, ikke fantes i docs/installasjon.md. Story 8.47: vinduet
        viser ikke lenger til delene, så $KiLokal og $KiEgen er borte."""
        inst = (ROT / "docs" / "installasjon.md").read_text(encoding="utf-8")
        assert '<a name="ki-teksten"></a>' in inst
        assert "<summary>Den lokale modellen for KI-teksten (valgfri)</summary>" in inst
        assert "<summary>Egen nøkkel til Gemini, Anthropic eller OpenAI (valgfri)</summary>" in inst
        assert "**Den lokale modellen uten Docker.**" in inst

    def test_hentingen_skriver_linja_en_gang(self, stier):  # noqa: F811
        """VG15. Ville feilet hvis linja om Ollama sto to ganger."""
        raa, base = stier
        _, _, ut = kjoer(raa, base, SjekketModell("Ollama svarer ikke (kjører den?)"))
        linjer = [l for l in ut.splitlines() if "Ollama svarer ikke" in l]
        assert len(linjer) == 1 and "docs/installasjon.md" in linjer[0]


def _reglene(css: str) -> list[tuple[str, str]]:
    """(velgerne, innholdet) for hver regel i stilarket, uten kommentarene og
    uten @-blokkene rundt."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    return [(v.strip(), i) for v, i in re.findall(r"([^{}@]+)\{([^{}]*)\}", css)]


class TestLenkefargen:
    """Spørsmål 26 (gruppens svar 12.11 kl. 19:06, tillegg 5 og 6): lenken
    «Slik slår du den på» har fargen til teksten rundt, med understrek, som de
    andre lenkene i appen. Regelen `a { color: inherit; … }` fra 8.26 gjør det
    etter flettingen av main 13.11, så stil.css trenger ingen egen regel."""

    def test_lenken_arver_fargen_og_er_understreket(self):
        """Ville feilet hvis den felles regelen for a ikke lenger arvet fargen,
        eller hvis en regel for lenken i .uten ga den en egen farge eller tok
        bort understreken, så den ble blå eller skilte seg fra de andre."""
        reglene = _reglene((ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8"))
        felles = [i for v, i in reglene if v == "a"]
        assert len(felles) == 1 and re.search(r"(^|;)\s*color:\s*inherit\s*(;|$)", felles[0]), felles
        assert "text-decoration:" not in felles[0].replace("text-decoration-", ""), felles
        for velgerne, innholdet in reglene:
            for velger in velgerne.split(","):
                if re.search(r"\.(uten|ki|boersdagen)\b[^,]*\ba\b", velger):
                    assert "color" not in innholdet and "text-decoration: none" not in innholdet, velger

    def test_malene_gir_lenken_ingen_egen_klasse(self):
        """Ville feilet hvis lenken fikk en klasse eller stil i malene, som en
        regel kunne farge annerledes enn teksten rundt."""
        for mal in ("aksje.html", "index.html"):
            tekst = (ROT / "src" / "templates" / mal).read_text(encoding="utf-8")
            assert tekst.count('<a href="{{ ki_teksten_url }}">Slik slår du den på</a>') == 1, mal
