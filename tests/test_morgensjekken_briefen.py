"""Morgensjekken og briefen: de godkjente tilleggene etter taggen telles i én linje.

Gruppens svar 21.12 kl. 18:52, 20:20 og 20:22 i docs/ai-prompts/2026-12-21.md.
Fem endringer i briefen etter arbeidskrav-product-brief-v8 er godkjent (regel 17).
De står i GODKJENTE_TILLEGG i .github/scripts/morgensjekk.py og telles i én
linje. Bare endringer som ikke står der, gir «MERK: briefen er endret», og
bare de gir MERK om fristen 27.09.

Skriptet kjøres med exec, som i tests/test_morgensjekken_9_23.py, mot et lite
repo i en midlertidig mappe. Mellom starten og del 7 settes GODKJENTE_TILLEGG
til hashene i det repoet. Ingen nettkall.
"""

import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

ROT = Path(__file__).resolve().parent.parent
SKRIPTET = ROT / ".github" / "scripts" / "morgensjekk.py"
BRIEF = "_bmad-output/planning-artifacts/product-brief.md"
TAGGEN = "arbeidskrav-product-brief-v9"
# Taggen er laget før fristen. En ny tag etter fristen gir MERK om fristen av
# seg selv (del 7, som før), og det skal ikke blandes med tilleggene.
TAGGEN_FOER_FRISTEN = "2026-09-20T12:00:00+00:00"


def _repo(
    tmp_path: Path, taggen: str, endringene: list[str], tilbake: bool = False
) -> tuple[Path, list[tuple[str, str]]]:
    """Briefen, taggen v9 med tiden taggen, og én commit i briefen for hver tid i
    endringene. Med tilbake setter den siste commiten briefen tilbake slik den
    var ved taggen. Gir mappa og (fullt hash, kort hash) for hver endring."""
    rot = tmp_path / "repo"
    (rot / BRIEF).parent.mkdir(parents=True)
    tom = tmp_path / "gitconfig"
    tom.write_text("", encoding="utf-8")
    miljo = {
        **os.environ,
        "GIT_CONFIG_GLOBAL": str(tom),
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "Test Person",
        "GIT_AUTHOR_EMAIL": "test@example.invalid",
        "GIT_COMMITTER_NAME": "Test Person",
        "GIT_COMMITTER_EMAIL": "test@example.invalid",
    }

    def git(*args, dato=None):
        env = dict(miljo, GIT_AUTHOR_DATE=dato, GIT_COMMITTER_DATE=dato) if dato else miljo
        r = subprocess.run(["git", "-C", str(rot), *args], env=env, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        return r.stdout.strip()

    git("init", "-q")
    (rot / BRIEF).write_text("versjon 9\n", encoding="utf-8")
    git("add", "-A")
    git("commit", "-q", "-m", "Briefen", dato=taggen)
    git("tag", "-a", TAGGEN, "-m", "v9", dato=taggen)
    hashene = []
    for nr, dato in enumerate(endringene, 1):
        tekst = "versjon 9\n" if tilbake and nr == len(endringene) else f"versjon 9, tillegg {nr}\n"
        (rot / BRIEF).write_text(tekst, encoding="utf-8")
        git("commit", "-q", "-am", f"Tillegg {nr}", dato=dato)
        hashene.append((git("log", "-1", "--format=%H"), git("log", "-1", "--format=%h")))
    return rot, hashene


def _kjoer(rot: Path, capsys, monkeypatch, godkjente: list[str], tz: str = "Europe/Oslo") -> list[str]:
    """Starten og del 7 med GODKJENTE_TILLEGG satt til godkjente, en morgen i
    desember, med TZ i miljøet for git satt til tz (som i 9.23)."""
    kilde = SKRIPTET.read_text(encoding="utf-8")
    assert kilde.count('TZ="Europe/Oslo"') == 1
    kilde = kilde.replace('TZ="Europe/Oslo"', f'TZ="{tz}"')
    monkeypatch.setattr(sys, "argv", [str(SKRIPTET), str(rot), "2026-12-21T07:00"])
    g = {"__name__": "morgensjekk"}
    exec(kilde.split("\n# 2. ", 1)[0], g)
    assert "GODKJENTE_TILLEGG" in g
    g["GODKJENTE_TILLEGG"] = {h: "21.12: en test (svaret kl. 18:52)" for h in godkjente}
    # Repoet her har ikke de kjente taggene, og de skulle gitt «finnes ikke
    # lenger». Bare linjene om briefen og fristen testes.
    g["KJENTE_TAGGER"] = {}
    capsys.readouterr()
    exec("# 7. " + kilde.split("\n# 7. ", 1)[1].split("\n# 8. ", 1)[0], g)
    return capsys.readouterr().out.splitlines()


ETTER_FRISTEN = [f"2026-12-{d:02d}T12:00:00+00:00" for d in (13, 14, 14, 14, 14)]


class TestTellelinja:
    def test_ett_godkjent_tillegg_gir_ingen_merk(self, tmp_path, capsys, monkeypatch):
        """Ville feilet hvis et godkjent tillegg ga «MERK: briefen er endret»
        eller MERK om fristen, eller ikke ble talt."""
        rot, hashene = _repo(tmp_path, TAGGEN_FOER_FRISTEN, ETTER_FRISTEN[:1])
        linjer = _kjoer(rot, capsys, monkeypatch, [h for h, _ in hashene])
        assert f"  1 godkjent tillegg etter {TAGGEN}, etter fristen 27.09" in linjer, linjer
        assert not [linje for linje in linjer if "MERK" in linje], linjer

    def test_en_ny_endring_gir_merk(self, tmp_path, capsys, monkeypatch):
        """Ville feilet hvis en endring som ikke er godkjent, ikke ga MERK, eller
        hvis MERK nevnte den godkjente."""
        rot, hashene = _repo(tmp_path, TAGGEN_FOER_FRISTEN, ETTER_FRISTEN[:2])
        (godkjent, kort_godkjent), (_, kort_ny) = hashene
        linjer = _kjoer(rot, capsys, monkeypatch, [godkjent])
        assert f"  1 godkjent tillegg etter {TAGGEN}, etter fristen 27.09" in linjer, linjer
        assert f"  MERK: briefen er endret etter {TAGGEN}: {kort_ny} 14.12 13:00 Tillegg 2" in linjer, linjer
        assert not [linje for linje in linjer if kort_godkjent in linje], linjer
        assert "  MERK: endring etter innleveringsfristen 27.09" in linjer, linjer

    def test_fem_godkjente_alle_etter_fristen(self, tmp_path, capsys, monkeypatch):
        """Ville feilet hvis flertall ga entall, hvis linja sa «5 av dem» i stedet
        for «alle» når alle kom etter fristen, eller hvis et godkjent tillegg ga
        MERK (svaret kl. 21:35, punkt 2)."""
        rot, hashene = _repo(tmp_path, TAGGEN_FOER_FRISTEN, ETTER_FRISTEN)
        linjer = _kjoer(rot, capsys, monkeypatch, [h for h, _ in hashene])
        assert f"  5 godkjente tillegg etter {TAGGEN}, alle etter fristen 27.09" in linjer, linjer
        assert not [linje for linje in linjer if "MERK" in linje], linjer

    def test_noen_foer_og_noen_etter_fristen(self, tmp_path, capsys, monkeypatch):
        """Gruppens svar kl. 20:22, punkt 4: linja sier hvor mange som kom etter
        fristen. To tillegg 22.09 og 25.09, tre etter 27.09."""
        tider = ["2026-09-22T12:00:00+00:00", "2026-09-25T12:00:00+00:00", *ETTER_FRISTEN[:3]]
        rot, hashene = _repo(tmp_path, "2026-09-20T12:00:00+00:00", tider)
        linjer = _kjoer(rot, capsys, monkeypatch, [h for h, _ in hashene])
        assert f"  5 godkjente tillegg etter {TAGGEN}, 3 av dem etter fristen 27.09" in linjer, linjer
        assert not [linje for linje in linjer if "MERK" in linje], linjer

    @pytest.mark.parametrize("tz", ["Europe/Oslo", "UTC"])
    def test_fristdagen_er_innenfor(self, tmp_path, capsys, monkeypatch, tz):
        """Gruppens svar kl. 20:30: en endring 27.09 er innenfor fristen, med
        datoen i norsk tid og >, som for taggene. 27.09 kl. 23:00 i Oslo
        (21:00 UTC, sommertid) er innenfor, og 28.09 kl. 00:30 i Oslo (27.09
        kl. 22:30 UTC) er etter. Ville feilet hvis datoen ble regnet i UTC, eller
        hvis fristdagen talte som etter."""
        tider = ["2026-09-27T21:00:00+00:00", "2026-09-27T22:30:00+00:00"]
        rot, hashene = _repo(tmp_path, "2026-09-20T12:00:00+00:00", tider)
        linjer = _kjoer(rot, capsys, monkeypatch, [h for h, _ in hashene], tz)
        assert f"  2 godkjente tillegg etter {TAGGEN}, 1 av dem etter fristen 27.09" in linjer, linjer
        assert not [linje for linje in linjer if "MERK" in linje], linjer

    def test_bare_foer_fristen_gir_bare_antallet(self, tmp_path, capsys, monkeypatch):
        """Ville feilet hvis linja nevnte fristen når ingen av tilleggene kom
        etter den, eller hvis tilleggene ga MERK (svaret kl. 21:35, punkt 2)."""
        tider = ["2026-09-22T12:00:00+00:00", "2026-09-25T12:00:00+00:00"]
        rot, hashene = _repo(tmp_path, "2026-09-20T12:00:00+00:00", tider)
        linjer = _kjoer(rot, capsys, monkeypatch, [h for h, _ in hashene])
        assert f"  2 godkjente tillegg etter {TAGGEN}" in linjer, linjer
        # Gjennomgangen (TH1, svaret kl. 21:30): heller ingen MERK.
        assert not [linje for linje in linjer if "MERK" in linje], linjer

    def test_en_ny_endring_foer_fristen_gir_merk_om_fristen(self, tmp_path, capsys, monkeypatch):
        """Gjennomgangen (AK1, svaret kl. 21:30): en endring som ikke er godkjent,
        gir MERK om fristen uansett datoen på commiten, også 25.09. Regelen om
        27.09 gjelder bare tellelinja. Ville feilet hvis datoen til den nye
        endringen ble sammenlignet med fristen."""
        tider = ["2026-09-25T12:00:00+00:00", ETTER_FRISTEN[0]]
        rot, hashene = _repo(tmp_path, TAGGEN_FOER_FRISTEN, tider)
        (_, kort_ny), (godkjent, _) = hashene
        linjer = _kjoer(rot, capsys, monkeypatch, [godkjent])
        assert f"  1 godkjent tillegg etter {TAGGEN}, etter fristen 27.09" in linjer, linjer
        assert f"  MERK: briefen er endret etter {TAGGEN}: {kort_ny} 25.09 14:00 Tillegg 1" in linjer, linjer
        assert "  MERK: endring etter innleveringsfristen 27.09" in linjer, linjer

    def test_tellelinja_staar_ogsaa_naar_briefen_er_uendret(self, tmp_path, capsys, monkeypatch):
        """Gjennomgangen (ECH2, svaret kl. 21:30): et godkjent tillegg som er
        tatt tilbake av en endring som ikke er godkjent, gir tellelinja og
        «uendret», og ingen MERK, fordi briefen er som ved taggen."""
        rot, hashene = _repo(tmp_path, TAGGEN_FOER_FRISTEN, ETTER_FRISTEN[:2], tilbake=True)
        godkjent = hashene[0][0]
        linjer = _kjoer(rot, capsys, monkeypatch, [godkjent])
        assert f"  1 godkjent tillegg etter {TAGGEN}, etter fristen 27.09" in linjer, linjer
        assert [linje for linje in linjer if linje.startswith(f"  briefen er uendret siden {TAGGEN} (")], linjer
        assert not [linje for linje in linjer if "MERK" in linje], linjer

    def test_uten_godkjente_som_foer(self, tmp_path, capsys, monkeypatch):
        """En ny endring uten godkjente gir det samme som før, og ingen tellelinje."""
        rot, hashene = _repo(tmp_path, TAGGEN_FOER_FRISTEN, ETTER_FRISTEN[:1])
        linjer = _kjoer(rot, capsys, monkeypatch, [])
        assert f"  MERK: briefen er endret etter {TAGGEN}: {hashene[0][1]} 13.12 13:00 Tillegg 1" in linjer, linjer
        assert "  MERK: endring etter innleveringsfristen 27.09" in linjer, linjer
        assert not [linje for linje in linjer if "godkjent" in linje], linjer


def _lista() -> dict:
    kilde = SKRIPTET.read_text(encoding="utf-8")
    g = {"__name__": "morgensjekk"}
    argv = sys.argv
    try:
        sys.argv = [str(SKRIPTET), str(ROT), "2026-12-21T07:00"]
        exec(kilde.split("\n# 1. ", 1)[0], g)
    finally:
        sys.argv = argv
    return g["GODKJENTE_TILLEGG"]


class TestLista:
    def test_de_fem_er_endringer_i_briefen_etter_v8(self):
        """Ville feilet hvis et hash i lista ikke var en endring i briefen etter
        arbeidskrav-product-brief-v8 i dette repoet, eller en av de fem manglet."""
        r = subprocess.run(
            ["git", "-C", str(ROT), "log", "--format=%H", "arbeidskrav-product-brief-v8..HEAD", "--", BRIEF],
            capture_output=True,
            text=True,
        )
        assert r.returncode == 0, r.stderr
        lista = _lista()
        assert set(lista) <= set(r.stdout.split())
        assert {h[:8] for h in lista} == {"ed6a7e42", "a73aadb7", "42295757", "567de1ad", "8021ad6d"}

    def test_hver_har_dato_og_svaret(self):
        """Hver linje har datoen og svaret eller beskjeden den bygger på."""
        for h, tekst in _lista().items():
            assert re.fullmatch(r"[0-9a-f]{40}", h), h
            # Gruppens svar kl. 20:28, punkt 1: alle måneder, ikke bare desember.
            assert re.match(r"\d\d\.\d\d: .+\((svaret|svarene|beskjeden) .+\)$", tekst), tekst

    def test_datoen_er_datoen_til_commiten(self):
        """Gjennomgangen (TH2, svaret kl. 21:30): datoen i hver linje er datoen
        til commiten i norsk tid, regnet av forfattertiden (%at) som i del 7.
        Ville feilet med en feil dato i en ny linje."""
        for h, tekst in _lista().items():
            r = subprocess.run(["git", "-C", str(ROT), "log", "-1", "--format=%at", h], capture_output=True, text=True)
            assert r.returncode == 0, r.stderr
            dato = datetime.fromtimestamp(int(r.stdout.strip()), ZoneInfo("Europe/Oslo")).strftime("%d.%m")
            assert tekst.startswith(f"{dato}: "), (h, tekst, dato)
