"""Story 3.6: ikonet og snarveien (del C, gruppens svar 10.11 kl. 14:07, og
tillegget om demoen kl. 15:57). Spesifikasjonen er
spec-3-6-ikonet-og-snarveien.md.

Ikonet prøves mot logoen i _ramme.html og mot filene i src/static, og
snarveien med PowerShell på Windows, med et skrivebord i tmp_path. Ingen
nettkall, og ingen snarvei lages på det ekte skrivebordet.
"""

import os
import re
import shutil
import struct
import subprocess
import zlib
from datetime import datetime, timezone
from pathlib import Path

import pytest

import app as app_modul
import demo
import ikon
from lagring_sqlite import demo_sti

ROT = Path(__file__).resolve().parent.parent
STATIC = ROT / "src" / "static"
POWERSHELL = shutil.which("powershell")


@pytest.fixture(autouse=True)
def fast_klokke(monkeypatch):
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc))


@pytest.fixture(scope="module")
def mal(tmp_path_factory):
    sti = tmp_path_factory.mktemp("demomal") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    return sti


@pytest.fixture
def klient(mal, monkeypatch):
    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(mal, sti)
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    return app_modul.app.test_client()


class TestIkonet:
    """Del 1: ikonet av logoen, som SVG, PNG og ICO, uten nye avhengigheter."""

    def test_filene_i_repoet_er_det_modulen_lager(self):
        """Ville feilet hvis en fil i src/static var laget av en annen tegning
        enn src/ikon.py, eller manglet. PNG-ene sammenlignes på pikslene, ikke
        på bytene, fordi zlib kan pakke likt innhold ulikt (gjennomgangen, BH1)."""
        assert (STATIC / "ikon.svg").read_text(encoding="utf-8") == ikon.svg()
        for n in ikon.IKON_STOERRELSER:
            assert _pikslene((STATIC / f"ikon-{n}.png").read_bytes()) == (n, ikon.tegn(n)), n
        for n, data in _ico_bildene((STATIC / "ikon.ico").read_bytes()):
            assert _pikslene(data) == (n, ikon.tegn(n)), n

    def test_stoerrelsene(self):
        """Ville feilet hvis en PNG hadde en annen størrelse enn navnet sier,
        eller ICO-fila manglet en størrelse til snarveien."""
        for n in ikon.IKON_STOERRELSER:
            data = (STATIC / f"ikon-{n}.png").read_bytes()
            assert data[:8] == b"\x89PNG\r\n\x1a\n"
            assert struct.unpack(">II", data[16:24]) == (n, n)
        ico = (STATIC / "ikon.ico").read_bytes()
        assert [n for n, _ in _ico_bildene(ico)] == list(ikon.ICO_STOERRELSER)

    def test_soeylene_er_logoen_i_toppen(self):
        """Ville feilet hvis ikonet hadde andre søyler enn logoen i toppen,
        eller den høye ikke var oransje."""
        ramme = (ROT / "src" / "templates" / "_ramme.html").read_text(encoding="utf-8")
        logo = ramme.split('<p class="logo">', 1)[1].split("</svg>", 1)[0]
        rektangler = re.findall(
            r'<rect class="soeyle( hoey)?" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" rx="([\d.]+)"/>',
            logo,
        )
        assert [
            (float(x), float(y), float(b), float(h), float(r), bool(hoey)) for hoey, x, y, b, h, r in rektangler
        ] == list(ikon.SOEYLENE)
        stil = (STATIC / "stil.css").read_text(encoding="utf-8")
        assert f"--oransje: #{''.join(f'{c:02X}' for c in ikon.ORANSJE)}" in stil
        assert f"--blekk: #{''.join(f'{c:02X}' for c in ikon.BLEKK)}" in stil
        assert ikon.svg().count("<rect") == 4

    @pytest.mark.parametrize("sti", ["/", "/min-liste", "/boersometer", "/aksje/BRFE", "/innstillinger", "/folg"])
    def test_hver_side_viser_ikonet_i_fanen(self, klient, sti):
        """Ville feilet hvis en side manglet ikonet i fanen, eller filen ikke
        kunne hentes. Demoen og den ekte versjonen bruker samme ramme."""
        html = klient.get(sti).get_data(as_text=True)
        for href in ("/static/ikon.svg", "/static/ikon-32.png", "/static/ikon-180.png"):
            assert f'href="{href}"' in html, (sti, href)
            assert klient.get(href).status_code == 200, href

    def test_ingen_nye_avhengigheter(self):
        """Ville feilet hvis ikonet trengte et bibliotek utenfor standardbiblioteket."""
        kilde = (ROT / "src" / "ikon.py").read_text(encoding="utf-8")
        importer = set(re.findall(r"^(?:import|from) (\w+)", kilde, re.M))
        assert importer <= {"struct", "zlib", "pathlib"}, importer


def _pikslene(png: bytes) -> tuple[int, bytes]:
    """Bredden og RGBA-pikslene i en PNG fra src/ikon.py (8 bit, farge 6, filter 0)."""
    assert png[:8] == b"\x89PNG\r\n\x1a\n"
    pos, idat, n = 8, b"", 0
    while pos < len(png):
        lengde, art = struct.unpack(">I4s", png[pos : pos + 8])
        data = png[pos + 8 : pos + 8 + lengde]
        assert struct.unpack(">I", png[pos + 8 + lengde : pos + 12 + lengde])[0] == zlib.crc32(art + data)
        if art == b"IHDR":
            n, hoeyde, dybde, farge = struct.unpack(">IIBB", data[:10])
            assert (hoeyde, dybde, farge) == (n, 8, 6)
        elif art == b"IDAT":
            idat += data
        pos += 12 + lengde
    raa = zlib.decompress(idat)
    rader = [raa[j * (n * 4 + 1) : (j + 1) * (n * 4 + 1)] for j in range(n)]
    assert all(r[0] == 0 for r in rader)
    return n, b"".join(r[1:] for r in rader)


def _ico_bildene(ico: bytes) -> list[tuple[int, bytes]]:
    """Størrelsen og PNG-en for hver oppføring i ICO-katalogen, med alle feltene sjekket."""
    reservert, art, antall = struct.unpack("<HHH", ico[:6])
    assert (reservert, art) == (0, 1)
    ut = []
    for i in range(antall):
        b, h, farger, _, plan, bit, lengde, start = struct.unpack("<BBBBHHII", ico[6 + 16 * i : 22 + 16 * i])
        assert (b, farger, plan, bit) == (h, 0, 1, 32)
        data = ico[start : start + lengde]
        n = b or 256
        assert struct.unpack(">II", data[16:24]) == (n, n)
        ut.append((n, data))
    assert start + lengde == len(ico)
    return ut


def _ps(skript: str, miljoe: dict[str, str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        [POWERSHELL, "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", skript],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env={**os.environ, **miljoe},
        timeout=60,
    )


@pytest.mark.skipif(os.name != "nt" or POWERSHELL is None, reason="snarveien lages bare i Windows")
class TestSnarveien:
    """Del 2: snarveien på skrivebordet i Windows, første gang. Story 8.47
    (gruppens svar 13.12 kl. 21:55 og 14.12 kl. 00:12): uten spørsmål. Et nei
    fra før 8.47 gjelder fortsatt, og en snarvei til en annen kopi starter
    denne kopien etterpå (spørsmål 3 i spesifikasjonen for 8.47)."""

    @staticmethod
    def _tilby(tmp_path, versjon, ja=None):
        rot = tmp_path / "rot"
        (rot / "src" / "static").mkdir(parents=True, exist_ok=True)
        (rot / "src" / "static" / "ikon.ico").write_bytes(b"")
        for fil in ("Start den ekte versjonen.cmd", "Start demoen.cmd"):
            (rot / fil).write_text("@echo off\n", encoding="utf-8")
        skrivebord = tmp_path / "skrivebord"
        skrivebord.mkdir(exist_ok=True)
        miljoe = {"OSE_SKRIVEBORD": str(skrivebord), "OSE_START_SVAR_JA": ja or ""}
        skript = (
            "[Console]::OutputEncoding = [Text.Encoding]::UTF8; "
            f". '{ROT / 'start' / 'snarvei.ps1'}'; Lag-Snarvei {versjon} '{rot}'"
        )
        return _ps(skript, miljoe), rot, skrivebord

    @staticmethod
    def _maalet(lnk: Path) -> tuple[str, str, str]:
        ut = _ps(
            f"$s = (New-Object -ComObject WScript.Shell).CreateShortcut('{lnk}'); "
            "[Console]::OutputEncoding = [Text.Encoding]::UTF8; Write-Output $s.TargetPath; Write-Output $s.IconLocation; Write-Output $s.WorkingDirectory",
            {},
        ).stdout.splitlines()
        return ut[0], ut[1], ut[2]

    @staticmethod
    def _nei(rot: Path, fil: str) -> None:
        (rot / "data").mkdir(parents=True, exist_ok=True)
        (rot / "data" / fil).write_text("Svaret var nei. Slett fila for å bli spurt igjen.\n", encoding="utf-8")

    @pytest.mark.parametrize(
        ("versjon", "navn", "fil"),
        [("ekte", "OSE Signal", "Start den ekte versjonen.cmd"), ("demo", "OSE Signal (demo)", "Start demoen.cmd")],
    )
    def test_snarveien_lages_med_ikonet_uten_spoersmaal(self, tmp_path, versjon, navn, fil):
        """Ville feilet hvis snarveien ikke ble laget, startet en annen fil
        enn dobbeltklikket, manglet ikonet, demoen fikk samme navn, eller
        vinduet spurte."""
        svar, rot, skrivebord = self._tilby(tmp_path, versjon)
        lnk = skrivebord / f"{navn}.lnk"
        assert lnk.exists(), svar.stdout + svar.stderr
        assert svar.stdout.strip() == f"Snarveien «{navn}» ligger på skrivebordet."
        maal, ikonet, mappe = self._maalet(lnk)
        assert Path(maal) == rot / fil
        # Ikonet er fila i src\static, og den finnes (gjennomgangen, VG5).
        fil_, nr = ikonet.rsplit(",", 1)
        assert Path(fil_) == rot / "src" / "static" / "ikon.ico" and Path(fil_).exists() and nr == "0"
        assert Path(mappe) == rot
        assert not (rot / "data").exists()

    def test_et_nei_fra_foer_gjelder(self, tmp_path):
        """Ville feilet hvis et nei fra før 8.47 ble overstyrt."""
        self._nei(tmp_path / "rot", "snarvei-nei-ekte")
        svar, _, skrivebord = self._tilby(tmp_path, "ekte")
        assert not list(skrivebord.iterdir()) and svar.stdout.strip() == ""

    def test_finnes_snarveien_skjer_ingenting(self, tmp_path):
        """Ville feilet hvis vinduet laget snarveien eller skrev noe igjen når
        den finnes."""
        self._tilby(tmp_path, "ekte")
        svar, rot, _ = self._tilby(tmp_path, "ekte")
        assert svar.stdout.strip() == "" and not (rot / "data").exists()

    def test_en_doed_snarvei_lages_paa_nytt(self, tmp_path):
        """Ville feilet hvis en snarvei til en slettet mappe ble stående
        (gjennomgangen, BH2), eller ble regnet som en annen kopi."""
        self._tilby(tmp_path, "ekte")
        lnk = tmp_path / "skrivebord" / "OSE Signal.lnk"
        _ps(
            f"$s = (New-Object -ComObject WScript.Shell).CreateShortcut('{lnk}'); $s.TargetPath = '{tmp_path / 'borte' / 'x.cmd'}'; $s.Save()",
            {},
        )
        svar, _, _ = self._tilby(tmp_path, "ekte")
        assert Path(self._maalet(lnk)[0]) == tmp_path / "rot" / "Start den ekte versjonen.cmd"
        assert svar.stdout.strip() == "Snarveien «OSE Signal» ligger på skrivebordet."

    @staticmethod
    def _pek(lnk: Path, maal: Path, argumenter: str = "") -> None:
        lnk.parent.mkdir(parents=True, exist_ok=True)
        _ps(
            f"$s = (New-Object -ComObject WScript.Shell).CreateShortcut('{lnk}'); $s.TargetPath = '{maal}'; "
            f"$s.Arguments = '{argumenter}'; $s.Save()",
            {},
        )

    @staticmethod
    def _argumentene(lnk: Path) -> str:
        return _ps(
            f"Write-Output ('[' + (New-Object -ComObject WScript.Shell).CreateShortcut('{lnk}').Arguments + ']')", {}
        ).stdout.strip()

    @staticmethod
    def _annen_kopi(tmp_path) -> Path:
        annen = tmp_path / "annen"
        annen.mkdir()
        for fil in ("Start den ekte versjonen.cmd", "Start demoen.cmd"):
            (annen / fil).write_text("@echo off\n", encoding="utf-8")
        return annen

    @pytest.mark.parametrize(
        ("versjon", "navn", "fil"),
        [("ekte", "OSE Signal", "Start den ekte versjonen.cmd"), ("demo", "OSE Signal (demo)", "Start demoen.cmd")],
    )
    def test_en_snarvei_til_en_annen_kopi_starter_denne_kopien(self, tmp_path, versjon, navn, fil):
        """Spørsmål 3 i 8.47 (før: spørsmål 8, svaret 11.11 kl. 13:47). Ville
        feilet hvis en snarvei til en annen kopi som finnes, ble stående,
        hvis vinduet spurte, eller hvis snarveien ikke fikk ikonet og mappa
        til denne kopien, eller argumenter fra den gamle ble stående (ECH3)."""
        annen = self._annen_kopi(tmp_path)
        lnk = tmp_path / "skrivebord" / f"{navn}.lnk"
        self._pek(lnk, annen / fil, "--gammel")
        assert self._argumentene(lnk) == "[--gammel]"
        svar, rot, _ = self._tilby(tmp_path, versjon)
        assert svar.stdout.strip() == f"Snarveien «{navn}» starter nå denne kopien.", svar.stdout + svar.stderr
        assert self._argumentene(lnk) == "[]"
        maal, ikonet, mappe = self._maalet(lnk)
        assert Path(maal) == rot / fil and Path(mappe) == rot
        assert Path(ikonet.rsplit(",", 1)[0]) == rot / "src" / "static" / "ikon.ico"
        assert not (rot / "data").exists() and not (annen / "data").exists()

    def test_et_nei_til_aa_flytte_fra_foer_gjelder(self, tmp_path):
        """Ville feilet hvis et nei fra før 8.47 til å la snarveien starte
        denne kopien ble overstyrt, eller gjaldt den andre kopien."""
        annen = self._annen_kopi(tmp_path)
        lnk = tmp_path / "skrivebord" / "OSE Signal.lnk"
        self._pek(lnk, annen / "Start den ekte versjonen.cmd")
        self._nei(tmp_path / "rot", "snarvei-nei-flytt-ekte")
        svar, _, _ = self._tilby(tmp_path, "ekte")
        assert svar.stdout.strip() == "" and Path(self._maalet(lnk)[0]) == annen / "Start den ekte versjonen.cmd"

    def test_en_snarvei_hit_med_andre_store_bokstaver_er_denne(self, tmp_path):
        """Ville feilet hvis en snarvei til denne kopien, skrevet med andre
        store og små bokstaver, ble regnet som en annen kopi."""
        rot = tmp_path / "rot"
        self._pek(tmp_path / "skrivebord" / "OSE Signal.lnk", Path(str(rot / "Start den ekte versjonen.cmd").upper()))
        # Gjennomgangen (BH5): snarveien har faktisk lagret stien med store bokstaver.
        assert self._maalet(tmp_path / "skrivebord" / "OSE Signal.lnk")[0].isupper()
        svar, rot, _ = self._tilby(tmp_path, "ekte")
        assert svar.stdout.strip() == "" and not (rot / "data").exists()

    def test_et_nei_til_aa_flytte_stopper_ikke_snarveien_naar_den_blir_doed(self, tmp_path):
        """Gjennomgangen av spørsmål 8 i 3.6 (ECH1). Ville feilet hvis et nei
        til å flytte snarveien stoppet en ny snarvei når den andre kopien er
        slettet."""
        annen = self._annen_kopi(tmp_path)
        lnk = tmp_path / "skrivebord" / "OSE Signal.lnk"
        self._pek(lnk, annen / "Start den ekte versjonen.cmd")
        self._nei(tmp_path / "rot", "snarvei-nei-flytt-ekte")
        shutil.rmtree(annen)
        svar, rot, _ = self._tilby(tmp_path, "ekte")
        assert svar.stdout.strip() == "Snarveien «OSE Signal» ligger på skrivebordet.", svar.stdout + svar.stderr
        assert Path(self._maalet(lnk)[0]) == rot / "Start den ekte versjonen.cmd"

    def test_en_snarvei_til_noe_annet_blir_staaende(self, tmp_path):
        """Gjennomgangen av spørsmål 8 i 3.6 (ECH3). Ville feilet hvis en
        snarvei med samme navn til noe annet enn startfila ble overskrevet."""
        annen = self._annen_kopi(tmp_path)
        noe = annen / "noe annet.cmd"
        noe.write_text("@echo off\n", encoding="utf-8")
        lnk = tmp_path / "skrivebord" / "OSE Signal.lnk"
        self._pek(lnk, noe)
        svar, rot, _ = self._tilby(tmp_path, "ekte")
        assert svar.stdout.strip() == "" and Path(self._maalet(lnk)[0]) == noe and not (rot / "data").exists()

    def test_ci_gir_ingen_snarvei(self, tmp_path):
        """Ville feilet hvis CI (OSE_START_SVAR_JA=1) laget en snarvei."""
        svar, rot, skrivebord = self._tilby(tmp_path, "ekte", "1")
        assert svar.returncode == 0 and not list(skrivebord.iterdir()) and not (rot / "data").exists()


class TestStartskriptet:
    def test_startskriptet_lager_snarveien_naar_appen_svarer(self):
        """Ville feilet hvis start.ps1 ikke laget snarveien, eller gjorde det
        før appen svarte."""
        tekst = (ROT / "start" / "start.ps1").read_text(encoding="utf-8-sig")
        assert ". (Join-Path $PSScriptRoot 'snarvei.ps1')" in tekst
        # Gjennomgangen (VG2, VG3, ECH2): med rota som argument, før ventingen
        # på serveren, og bare mens den kjører. Story 8.47: med adressen til
        # lenken etter nettleseren (test_installasjonen_uten_hjelp_8_47.py).
        kall = (
            "Snarvei-Og-Nettleser $Versjon (Split-Path -Parent $PSScriptRoot) "
            "{ -not $server.HasExited } { Start-Process $Adresse } $Adresse"
        )
        assert tekst.count(kall) == 1
        assert tekst.index(kall) < tekst.index("$server.WaitForExit()")
        assert (ROT / "start" / "snarvei.ps1").read_bytes().startswith(b"\xef\xbb\xbf")


class TestDokumentene:
    """Del 3: README-en og installasjonen sier det, og at mobil kommer senere."""

    def test_readme_og_installasjonen(self):
        """Ville feilet hvis README-en eller installasjonen ikke nevnte
        snarveien, ikonet eller at mobil kommer senere."""
        readme = (ROT / "README.md").read_text(encoding="utf-8")
        # Story 9.35 (gruppens svar 14.12 kl. 00:21): snarveien står i stegene og i
        # «Bare se demoen?», og ikonet i «Ekstra, ferdig». Var «snarveien «OSE Signal»
        # med ikonet på skrivebordet, eller «OSE Signal (demo)» for demoen».
        # Svarene kl. 14:05–15:10 (`bcc2f20f`) og malen 02:00 (`ec26817d`): de to snarveiene
        # står i tabellen i steg 6, og ikonet i punktet om installasjonen uten valg. Setningen
        # om at begge kan ligge på samme maskin, sto i «Bare se demoen?», som er tatt ut.
        assert "| Den ekte versjonen | snarveien «OSE Signal» | «Start den ekte versjonen» |" in readme
        assert "| Demoen | snarveien «OSE Signal (demo)» | «Start demoen» |" in readme
        assert "- Installasjonen uten valg: Gemma, snarveien og nettsiden av seg selv, og ikonet i fanen\n" in readme
        assert "Der står også snarveien på skrivebordet i Windows" in readme
        # Story 9.19 (gruppens svar 17.11 kl. 18:26): «mobil kanskje kommer senere»,
        # likt i README-en og installasjonen. Ville feilet med de gamle ordene igjen.
        # Story 9.32 (gruppens svar 04.12 kl. 18:42–18:48): setningen om mobil står bare i linja om
        # bildene fra smal skjerm, og er tatt ut av avsnittet «Første gang». Svaret 17.11 er
        # erstattet bare for README-en; installasjonen har setningen som før.
        assert "Mobil kommer kanskje senere" not in readme
        # Story 9.35 (gruppens svar 14.12 kl. 01:21 og samlet1 kl. 01:23): linja om 390 px
        # er tatt ut, og mobil står under «Senere, ikke i v1». Svaret 04.12 er erstattet
        # for README-en; installasjonen har setningen som før.
        assert "så mobil kanskje kommer senere." not in readme
        # Malen 02:00 (`ec26817d`): «Senere, ikke i v1» er en overskrift, ikke en knapp.
        senere = readme.split("\n### Senere, ikke i v1\n", 1)[1].split("\n## ", 1)[0]
        assert "- **Mobil:** appen svarer bare på maskinen den kjører på." in senere
        assert "Mobil kommer i en senere versjon" not in readme
        inst = (ROT / "docs" / "installasjon.md").read_text(encoding="utf-8")
        assert "snarveien «OSE Signal» på skrivebordet, eller «OSE Signal (demo)» for demoen" in inst
        assert "Ikonet er de tre søylene fra logoen" in inst and "Mobil kommer kanskje senere." in inst
        assert "Mobil kommer i en senere versjon" not in inst
        # Spørsmål 8 (gruppens svar 11.11 kl. 13:47): én setning om en
        # snarvei til en annen kopi. Ville feilet hvis den manglet.
        # Story 8.47 (spørsmål 3): uten spørsmål starter snarveien denne kopien.
        assert (
            "Starter snarveien en annen kopi av appen, starter den denne kopien etterpå, og vinduet sier det." in inst
        )
