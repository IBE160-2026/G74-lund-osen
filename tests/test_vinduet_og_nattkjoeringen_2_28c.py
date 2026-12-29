"""Story 2.28 del 3: vinduet over kl. 22, én henting av gangen, og
nattkjøringen (spec-2-28c-vinduet-og-nattkjoeringen.md, C1–C12, gruppens svar
27.12 kl. 20:15).

Ingen nettkall, ingen modell og ingen jobb i Oppgaveplanlegger (C12). Skriptene
som legger inn og tar bort nattkjøringen, kjøres aldri som de er: testen som
kjører legg-inn-skriptet, bytter ut Register-ScheduledTask med en falsk i en
kopi under tmp_path. kveldshenting.ps1 kjøres som i tests/test_kveldshenting.py,
med en falsk uv og en falsk docker.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
import time
from contextlib import contextmanager
from datetime import date, datetime, timedelta
from pathlib import Path

import pytest

import fetch_prices as fp
import hentelaas
import lagring_sqlite
import test_omsetning as maalingen
from indeksdata import HOVEDINDEKS
from test_docker import ROT
from test_fetch_prices import (
    ETTER_30_MIN,
    KALL,
    NOEKKEL,
    OEYEBLIKK_22_09,
    hovedhenting,
    ingen_kall,
    ingen_noekkel,
    kjoer_23,
    kjoer_23_kode,
    serie_til,
)
from test_kveldshenting import JOBBEN, NOEKKELEN, _git, _kjoer, _kode, _loggen, paa_windows

NATT_LEGG_INN = ROT / "start" / "legg-inn-nattkjoeringen.ps1"
NATT_TA_BORT = ROT / "start" / "ta-bort-nattkjoeringen.ps1"
NATTNAVNET = "OSE Signal nattkjøring"
KVELDSNAVNET = "OSE Signal kveldshenting"

# sha256 av _kode(start/kveldshenting.ps1) på main ae41e851, før del 3: linjene
# uten kommentarer og tomme linjer, strippet og skilt med linjeskift. Ingen av
# dem inneholder «Natt».
KVELDSSKRIPTET_FOER = "5c937b2319659e299cb0d7f7868971b62f921de45c831be95b034bd14e113bb2"

# Svar 2b: de eneste linjene -Natt legger til i kveldshenting.ps1.
NATTLINJENE = [
    "[switch]$Natt,",
    "if ($Natt) { $midnatt = ([DateTimeOffset]::new((Get-Date).Date.AddDays(-1))).ToString('yyyy-MM-ddTHH:mm:sszzz') }",
    "if ($Natt) { $argumenter += '-Natt' }",
]


# Svar 2b: -Natt i kveldshenting.ps1.


def test_uten_natt_er_kveldsskriptet_det_samme_som_foer():
    """Svar 2b: uten -Natt gjør kveldshenting.ps1 nøyaktig det samme som før del
    3. Ville feilet hvis en linje som ikke handler om -Natt, var endret, lagt
    til eller tatt bort, også bare et tegn."""
    linjer = [linje for linje in _kode(JOBBEN).splitlines() if "Natt" not in linje]
    assert hashlib.sha256("\n".join(linjer).encode()).hexdigest() == KVELDSSKRIPTET_FOER


def test_natt_endrer_bare_midnatt_og_argumentene_til_den_nye_versjonen():
    """Svar 2b: ville feilet hvis -Natt gjorde noe annet enn å flytte midnatt
    én dag tilbake og gi -Natt videre når skriptet kjøres på nytt etter
    utsjekken, eller hvis midnatt ble flyttet etter at commiten var valgt."""
    kode = _kode(JOBBEN)
    assert [linje for linje in kode.splitlines() if "Natt" in linje] == NATTLINJENE
    i_dag = kode.index("$midnatt = ([DateTimeOffset]::new((Get-Date).Date)).ToString('yyyy-MM-ddTHH:mm:sszzz')")
    assert i_dag < kode.index(NATTLINJENE[1]) < kode.index("$commit = ")
    assert kode.index("if ($BareUtsjekk) { $argumenter += '-BareUtsjekk' }") < kode.index(NATTLINJENE[2])
    assert kode.index(NATTLINJENE[2]) < kode.index("& (Join-Path $PSHOME 'powershell.exe') @argumenter")


def _til_over_midnatt(naa: datetime) -> float:
    """Sekundene å vente når det er under to minutter til midnatt, ellers 0."""
    midnatt = (naa + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
    igjen = (midnatt - naa).total_seconds()
    return igjen + 1 if igjen < 120 else 0


@pytest.mark.parametrize(
    ("naa", "ventet"),
    [
        (datetime(2026, 12, 28, 23, 59, 30), 31),
        (datetime(2026, 12, 28, 23, 57), 0),
        (datetime(2026, 12, 29, 0, 0), 0),
    ],
)
def test_vent_over_midnatt(naa, ventet):
    """Story 8.57 (693, TH5 i gjennomgangen av del 3): ville feilet hvis
    ventetiden sluttet før midnatt, eller testene ventet uten grunn."""
    assert _til_over_midnatt(naa) == ventet


def test_commitene_lages_etter_ventingen_over_midnatt(tmp_path, monkeypatch):
    """TH1 i gjennomgangen av 8.57 (gruppens svar 28.12 kl. 16:01): ville
    feilet hvis _tre_commits ikke ventet, eller laget noe før den ventet, så
    «i går» var en annen dag når skriptet valgte commiten."""

    class Venter(Exception):
        pass

    def sov(sekunder):
        raise Venter(sekunder)

    monkeypatch.setattr(sys.modules[__name__], "_til_over_midnatt", lambda _naa: 31)
    monkeypatch.setattr(time, "sleep", sov)
    with pytest.raises(Venter) as venting:
        _tre_commits(tmp_path)
    assert venting.value.args == (31,) and not list(tmp_path.iterdir())


def _tre_commits(tmp_path: Path, a_endret: bool = False) -> dict[str, Path | str]:
    """origin, hovedkopien og jobbens arbeidskopi, som _oppsett i
    test_kveldshenting.py, men med tre commiter: A i forgårs kl. 12, B i går
    kl. 12 og C nå. Arbeidskopien står løsrevet på C. Med a_endret har A en
    annen kveldshenting.ps1 enn B og C, så utsjekken av A endrer skriptet."""
    time.sleep(_til_over_midnatt(datetime.now()))
    origin, hoved, jobb = tmp_path / "origin.git", tmp_path / "hoved", tmp_path / "jobb"
    subprocess.run(["git", "init", "-q", "--bare", str(origin)], check=True, capture_output=True)
    _git(origin, "symbolic-ref", "HEAD", "refs/heads/main")
    subprocess.run(["git", "clone", "-q", str(origin), str(hoved)], check=True, capture_output=True)
    _git(hoved, "symbolic-ref", "HEAD", "refs/heads/main")
    (hoved / "start").mkdir()
    skriptet = hoved / "start" / "kveldshenting.ps1"
    (hoved / ".gitignore").write_text("data/\n.env\n", encoding="utf-8")
    naa = datetime.now().astimezone()
    commiter = {}
    for navn, dager in (("A", 2), ("B", 1), ("C", 0)):
        innhold = JOBBEN.read_bytes()
        if navn == "A" and a_endret:
            innhold += "# commiten fra i forgårs\r\n".encode()
        skriptet.write_bytes(innhold)
        (hoved / f"{navn}.txt").write_text(navn, encoding="utf-8")
        _git(hoved, "add", ".")
        tid = (naa - timedelta(days=dager)).replace(hour=12, minute=0, second=0, microsecond=0) if dager else None
        _git(hoved, "commit", "-q", "-m", navn, dato=tid.isoformat() if tid else None)
        commiter[navn] = _git(hoved, "rev-parse", "HEAD")
    _git(hoved, "push", "-q", "origin", "main")
    _git(hoved, "worktree", "add", "-q", "--detach", str(jobb), commiter["C"])
    (hoved / "data").mkdir()
    subprocess.run(
        ["cmd.exe", "/c", "mklink", "/J", str(jobb / "data"), str(hoved / "data")], check=True, capture_output=True
    )
    (hoved / ".env").write_text(f"EODHD_API_KEY={NOEKKELEN}\n", encoding="utf-8")
    os.link(hoved / ".env", jobb / ".env")
    return {"hoved": hoved, "jobb": jobb, **commiter}


@paa_windows
def test_uten_natt_brukes_commiten_fra_midnatt_i_dag(tmp_path):
    """Svar 2b: ville feilet hvis kveldsjobben uten -Natt valgte commiten fra
    i forgårs (A) når commiten fra i går (B) er den siste før midnatt i dag."""
    oppsett = _tre_commits(tmp_path)
    kode, utskrift = _kjoer(tmp_path, oppsett["jobb"] / "start" / "kveldshenting.ps1", oppsett["hoved"], "-BareUtsjekk")
    assert kode == 0, utskrift
    assert _git(oppsett["jobb"], "rev-parse", "HEAD") == oppsett["B"]
    assert f"Arbeidskopien står på {oppsett['B']}" in _loggen(oppsett["hoved"])


@paa_windows
def test_natt_bruker_commiten_fra_midnatt_dagen_foer(tmp_path):
    """Svar 2b: ville feilet hvis nattkjøringen kjørte commiten fra i går (B),
    som kveldsjobben først kjører i kveld, i stedet for den fra i forgårs (A),
    som kvelden før kjørte."""
    oppsett = _tre_commits(tmp_path)
    jobben = oppsett["jobb"] / "start" / "kveldshenting.ps1"
    kode, utskrift = _kjoer(tmp_path, jobben, oppsett["hoved"], "-BareUtsjekk", "-Natt")
    assert kode == 0, utskrift
    assert _git(oppsett["jobb"], "rev-parse", "HEAD") == oppsett["A"]
    assert not (oppsett["jobb"] / "B.txt").exists()
    assert f"Arbeidskopien står på {oppsett['A']}" in _loggen(oppsett["hoved"])


@paa_windows
def test_natt_gis_videre_til_den_nye_versjonen_etter_utsjekken(tmp_path):
    """Svar 2b: endrer utsjekken skriptet, kjøres den nye versjonen én gang.
    Ville feilet hvis -Natt ikke ble gitt videre: da ville den nye versjonen
    valgt B og sjekket ut den."""
    oppsett = _tre_commits(tmp_path, a_endret=True)
    jobben = oppsett["jobb"] / "start" / "kveldshenting.ps1"
    kode, utskrift = _kjoer(tmp_path, jobben, oppsett["hoved"], "-BareUtsjekk", "-Natt")
    assert kode == 0, utskrift
    assert "Skriptet ble endret av utsjekken" in _loggen(oppsett["hoved"])
    assert _git(oppsett["jobb"], "rev-parse", "HEAD") == oppsett["A"]


# Svar 1a: nattjobben er en egen jobb, med egne skript i start/ (C8–C10).


def test_nattjobben_har_eget_navn_og_ta_bort_finner_den():
    """C10: ville feilet hvis nattjobben het det samme som kveldsjobben, så
    den ene erstattet den andre, eller ta-bort-skriptet lette etter en annen
    jobb enn den som ble lagt inn."""
    assert NATTNAVNET != KVELDSNAVNET
    for sti in (NATT_LEGG_INN, NATT_TA_BORT):
        assert sti.read_bytes().startswith(b"\xef\xbb\xbf"), sti.name
        assert f"$Navn = '{NATTNAVNET}'" in _kode(sti)
        assert KVELDSNAVNET not in _kode(sti)
    assert "Unregister-ScheduledTask -TaskName $Navn -Confirm:$false" in _kode(NATT_TA_BORT)


def test_nattjobben_starter_kveldsskriptet_med_natt_kl_02_15_og_vekker_pc_en():
    """C8: ville feilet hvis nattjobben startet et annet skript, uten -Natt,
    på en annen tid, i UTC (med Z), med gjentakelse, uten WakeToRun, eller med
    andre innstillinger enn kveldsjobben for nye og tapte kjøringer."""
    kode = _kode(NATT_LEGG_INN)
    assert "$Skript = Join-Path $Arbeidskopi 'start\\kveldshenting.ps1'" in kode
    assert '-File `"$Skript`" -Hovedkopi `"$Hovedkopi`" -Natt' in kode
    assert "if ($Arbeidskopi -eq $Hovedkopi) {" in kode
    assert "New-ScheduledTaskTrigger -Daily -At $dato.Date.AddHours(2).AddMinutes(15)" in kode
    assert "$utloeser.StartBoundary = $dato.Date.AddHours(2).AddMinutes(15).ToString('yyyy-MM-ddTHH:mm:ss')" in kode
    assert "Repetition" not in kode
    assert "-WakeToRun" in kode
    assert "-MultipleInstances IgnoreNew" in kode
    assert "$innstillinger.StartWhenAvailable = $false" in kode and "-StartWhenAvailable" not in kode
    assert "-ExecutionTimeLimit (New-TimeSpan -Hours 1)" in kode
    assert "-LogonType Interactive -RunLevel Limited" in kode
    assert kode.count("Register-ScheduledTask ") == 1


@paa_windows
def test_nattjobben_er_det_spesifikasjonen_sier_uten_aa_legges_inn(tmp_path):
    """C8 og C12: skriptet kjøres i en kopi der Register-ScheduledTask er byttet
    med en falsk, så ingen jobb legges inn. Ville feilet hvis jobben fikk en
    annen start enn 02:15 lokal tid, ikke vekket PC-en, tok igjen tapte
    kjøringer, startet en ny mens en går, kjørte uten innlogging, eller ikke
    ga -Natt til kveldsskriptet i arbeidskopien."""
    tekst = NATT_LEGG_INN.read_text(encoding="utf-8-sig")
    assert tekst.count("Register-ScheduledTask ") == 1
    hoved, jobb = tmp_path / "hoved", tmp_path / "jobb"
    (hoved / "start").mkdir(parents=True)
    (jobb / "start").mkdir(parents=True)
    (jobb / "start" / "kveldshenting.ps1").write_bytes(JOBBEN.read_bytes())
    kopi = hoved / "start" / "legg-inn-nattkjoeringen.ps1"
    kopi.write_text(tekst.replace("Register-ScheduledTask ", "Registrer-Falsk "), encoding="utf-8-sig")
    # Gruppens melding 27.12 kl. 20:24: den ekte Register-ScheduledTask kan aldri kalles. Kopien nevner
    # den ikke, og navnet er i tillegg skygget av en funksjon som stopper.
    assert "Register-ScheduledTask" not in kopi.read_text(encoding="utf-8-sig")
    ut = tmp_path / "jobben.json"
    falsk = (
        "function Registrer-Falsk { param($TaskName, $Action, $Trigger, $Settings, $Principal, $Description, [switch]$Force)\n"
        '  [pscustomobject]@{ Navn = $TaskName; Start = $Trigger.StartBoundary; Gjentakelse = "$($Trigger.Repetition.Interval)";\n'
        "    Vekker = $Settings.WakeToRun; TarIgjen = $Settings.StartWhenAvailable;\n"
        '    Flere = "$($Settings.MultipleInstances)"; Grense = $Settings.ExecutionTimeLimit;\n'
        '    Innlogging = "$($Principal.LogonType)"; Argumenter = $Action.Arguments; Mappe = $Action.WorkingDirectory }'
        f" | ConvertTo-Json | Set-Content -LiteralPath '{ut}' -Encoding UTF8 }}\n"
        "function Register-ScheduledTask { throw 'Den ekte Register-ScheduledTask skal aldri kalles.' }\n"
        # Før skriptet: begge navnene må peke på en funksjon her. Ellers stopper kommandoen med kode 9
        # uten å kjøre skriptet.
        "foreach ($n in 'Registrer-Falsk', 'Register-ScheduledTask') {\n"
        "  if ((Get-Command $n -ErrorAction SilentlyContinue).CommandType -ne 'Function') { Write-Output \"IKKE FALSK: $n\"; exit 9 }\n"
        "}\n"
    )
    powershell = Path(os.environ["SYSTEMROOT"]) / "System32" / "WindowsPowerShell" / "v1.0" / "powershell.exe"
    svar = subprocess.run(
        [
            str(powershell),
            "-NoProfile",
            "-NonInteractive",
            "-ExecutionPolicy",
            "Bypass",
            "-Command",
            falsk + f"& '{kopi}' -Arbeidskopi '{jobb}' -FoersteDato 2026-12-28",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
    )
    assert svar.returncode != 9 and "IKKE FALSK" not in svar.stdout, svar.stdout + svar.stderr
    assert svar.returncode == 0, svar.stdout + svar.stderr
    jobben = json.loads(ut.read_text(encoding="utf-8-sig"))
    assert jobben["Navn"] == NATTNAVNET
    assert jobben["Start"] == "2026-12-28T02:15:00"
    assert jobben["Gjentakelse"] == ""
    assert jobben["Vekker"] is True and jobben["TarIgjen"] is False
    assert jobben["Flere"] == "IgnoreNew" and jobben["Grense"] == "PT1H"
    assert jobben["Innlogging"] == "Interactive"
    assert jobben["Argumenter"].endswith(f'-File "{jobb / "start" / "kveldshenting.ps1"}" -Hovedkopi "{hoved}" -Natt')
    assert Path(jobben["Mappe"]) == jobb
    assert "02:15" in svar.stdout and NATTNAVNET in svar.stdout


def test_kveldsjobben_er_uroert_av_nattjobben():
    """C9: ville feilet hvis legg-inn-kveldshentingen.ps1 fikk WakeToRun,
    -Natt eller en tid om natta."""
    kode = _kode(ROT / "start" / "legg-inn-kveldshentingen.ps1")
    assert "-WakeToRun" not in kode and "Natt" not in kode and "AddHours(2)" not in kode


# C1–C3: én henting av gangen (AK3, ECH3 i del 1), kode 7 (gruppens melding kl. 20:24).

KODEN = 7
# Story 8.57 (C2): den som holder låsen, kan være målingen eller --hent-boerslista,
# så linja sier ikke hva den andre henter.
LINJA_VED_7 = "En annen henting kjører nå, så denne stopper før kvoten leses. 0 kall brukt. Kode 7 (story 2.28)."


def _ingen_lesing(_noekkel):
    pytest.fail("kvoten skal ikke leses når en annen henting kjører")


@contextmanager
def _holdt(base: Path):
    """Låsen holdt av en annen åpning av fila, som en annen prosess. Fillåsen
    i Windows og flock gjelder per åpning, også i samme prosess."""
    with hentelaas.en_av_gangen(base, lambda _tekst: None):
        yield


def _ledig(base: Path) -> bool:
    try:
        with hentelaas.en_av_gangen(base, lambda _tekst: None):
            return True
    except SystemExit:
        return False


@pytest.fixture
def stier(tmp_path):
    return tmp_path / "data" / "raa", tmp_path / "data" / "db" / "ose.db"


def test_koden_er_7_og_ikke_en_av_de_andre():
    """Gruppens melding kl. 20:24: ville feilet hvis koden var 5 eller 6, som
    --sjekk-noekkel bruker, eller en av kodene 0–4 fra hentingen."""
    assert hentelaas.KODE_EN_ANNEN_HENTER == KODEN == fp.KODE_EN_ANNEN_HENTER
    andre = {0, 1, 2, fp.KODE_BARE_INDEKSEN, fp.KODE_BARE_TATT_INN, fp.KODE_NOEKKEL_AVVIST, fp.KODE_NOEKKEL_USJEKKET}
    assert KODEN not in andre


def test_laasfila_ligger_ved_siden_av_basen(stier):
    """C3: ville feilet hvis låsen lå i data/ utenfor mappa Docker deler, eller
    et annet sted enn ved basen under tmp_path."""
    raa, base = stier
    assert hentelaas.laasfil(base) == base.parent / "henting.laas"
    kjoer_23(raa, base, OEYEBLIKK_22_09)
    assert hentelaas.laasfil(base).is_file()
    assert not (raa / "henting.laas").exists() and not (base.parents[1] / "henting.laas").exists()


def test_hentingen_med_laasen_tatt_bruker_ingen_kall(stier):
    """C1: ville feilet hvis hentingen leste nøkkelen eller /api/user, gjorde
    et kall, skrev kursfila eller kvote.json, eller ga en annen kode enn 7,
    mens en annen henting kjører. ECH3: to hentinger samtidig brukte før
    begge kallene."""
    raa, base = stier
    with _holdt(base):
        kode, kall, ut = kjoer_23_kode(raa, base, OEYEBLIKK_22_09, nokkel=ingen_noekkel, les_kvote=_ingen_lesing)
    assert kode == KODEN and kall == []
    # Rettet 28.12 (story 8.57, C2, gruppens svar kl. 12:22): den hele linja. Var
    # «En annen henting kjører nå» og «0 kall brukt» hver for seg.
    assert LINJA_VED_7 in ut and "Den andre henter" not in ut
    assert not (base.parent / "kvote.json").exists()
    assert not raa.exists() or not any(raa.iterdir())


def test_en_laasfil_som_ikke_kan_aapnes_stopper_foer_kallene(stier):
    """Story 8.57 (689, TH1 i gjennomgangen av del 3): låsfila er en mappe, så
    den kan ikke åpnes. Ville feilet hvis hentingen gikk uten lås, eller ga
    kode 7 som om en annen hentet."""
    raa, base = stier
    hentelaas.laasfil(base).mkdir(parents=True)
    kode, kall, ut = kjoer_23_kode(raa, base, OEYEBLIKK_22_09, nokkel=ingen_noekkel, les_kvote=_ingen_lesing)
    assert kode == 1 and kall == [] and not base.exists()
    assert "Låsfila henting.laas kunne ikke åpnes (" in ut and "så det hentes ikke. 0 kall brukt." in ut


def test_nytt_forsoek_med_laasen_tatt_bruker_ingen_kall(stier):
    """C1: ville feilet hvis bare hovedhentingen tok låsen, og et nytt
    forsøk (2.3b) kunne gå samtidig med en annen henting."""
    raa, base = stier
    hovedhenting(stier, feiler=("DNB",))
    with _holdt(base):
        kode, kall, _ = kjoer_23_kode(raa, base, ETTER_30_MIN, les_kvote=_ingen_lesing)
    assert kode == KODEN and kall == []


def test_bare_hovedindeksen_med_laasen_tatt_bruker_ingen_kall(stier):
    """Story 8.57 (695, AK4 i gjennomgangen av del 3): aksjene er hentet, og
    bare hovedindeksen mangler. Ville feilet hvis det ene kallet gikk mens en
    annen henting kjører. Uten låsen går det."""
    raa, base = stier

    def uten_indeksen(ticker, *_):
        if ticker == HOVEDINDEKS.ticker:
            raise RuntimeError("nei")
        return serie_til(date(2026, 9, 22))

    assert kjoer_23_kode(raa, base, OEYEBLIKK_22_09, uten_indeksen)[0] == fp.KODE_BARE_INDEKSEN
    with _holdt(base):
        kode, kall, _ = kjoer_23_kode(raa, base, ETTER_30_MIN, ingen_kall, les_kvote=_ingen_lesing)
    assert kode == KODEN and kall == []
    kall = kjoer_23(raa, base, ETTER_30_MIN)[1]
    assert kall == [HOVEDINDEKS.ticker]


def test_lista_over_oslo_boers_med_laasen_tatt_bruker_ingen_kall(stier):
    """C1: ville feilet hvis --hent-boerslista tok kallet mens en annen
    henting kjører."""
    _, base = stier
    linjer = []
    with _holdt(base), pytest.raises(SystemExit) as slutt:
        fp.hent_boerslista_kommando(
            base,
            (base.parent / "boerslista",),
            NOEKKEL,
            ingen_kall,
            _ingen_lesing,
            lambda: OEYEBLIKK_22_09,
            linjer.append,
        )
    assert slutt.value.code == KODEN
    assert any("En annen henting kjører nå" in linje for linje in linjer)


def test_maalingen_med_laasen_tatt_bruker_ingen_kall(tmp_path):
    """C1: ville feilet hvis målingen brukte kallene mens en annen henting
    kjører. Den leser kvoten før hentingen har brukt sine."""
    maalingen._fyll(maalingen.ONSDAG.date())
    kvoten = maalingen.Kvote()
    with _holdt(lagring_sqlite.BASE_STI), pytest.raises(SystemExit) as slutt:
        maalingen._kjoer(tmp_path, kvoten)
    assert slutt.value.code == KODEN and kvoten.kall == []


def test_laasen_slippes_etter_en_henting_en_kode_og_et_avbrudd(stier):
    """C2: ville feilet hvis låsen ble holdt etter en vanlig henting, etter en
    henting som stopper med en kode, eller etter Ctrl+C."""
    raa, base = stier
    fil, kall, _ = kjoer_23(raa, base, OEYEBLIKK_22_09)
    assert fil is not None and len(kall) == KALL and _ledig(base)
    raa2, base2 = raa.parent / "raa2", base.parent.parent / "db2" / "ose.db"
    hovedhenting((raa2, base2), feiler=("DNB",))
    assert _ledig(base2)

    def avbryt(*_):
        raise KeyboardInterrupt

    raa3, base3 = raa.parent / "raa3", base.parent.parent / "db3" / "ose.db"
    with pytest.raises(KeyboardInterrupt):
        kjoer_23(raa3, base3, OEYEBLIKK_22_09, avbryt)
    assert _ledig(base3)


def test_en_prosess_som_drepes_holder_ikke_laasen(tmp_path):
    """C2: ville feilet hvis låsen var en fil som måtte ryddes etter en
    prosess som krasjet, slik at neste henting aldri kom i gang."""
    base = tmp_path / "db" / "ose.db"
    kode = (
        "import sys, time\nimport hentelaas\n"
        f"with hentelaas.en_av_gangen(__import__('pathlib').Path(r'{base}'), print):\n"
        "    print('TATT', flush=True)\n    time.sleep(60)\n"
    )
    miljoe = {**os.environ, "PYTHONPATH": str(ROT / "src")}
    prosess = subprocess.Popen([sys.executable, "-c", kode], stdout=subprocess.PIPE, text=True, env=miljoe)
    try:
        assert prosess.stdout.readline().strip() == "TATT"
        assert not _ledig(base)
    finally:
        prosess.kill()
        prosess.wait(timeout=30)
    # --dokumentene 27.12 kl. 23:55: Windows slipper låsene til en drept prosess
    # litt etter at den er borte, og under last kom testen før. Låsen skal være
    # ledig innen 10 sekunder.
    for _ in range(100):
        if _ledig(base):
            break
        time.sleep(0.1)
    assert _ledig(base)


def test_demobasen_tar_ingen_laas(stier, monkeypatch):
    """C3: ville feilet hvis vernet mot demobasen kom etter låsen, så en
    demobase fikk en låsfil."""
    raa, base = stier

    def demo(*_):
        raise SystemExit(1)

    monkeypatch.setattr(fp, "nekt_demobase", demo)
    with pytest.raises(SystemExit):
        fp.kjoer(raa, base, OEYEBLIKK_22_09, NOEKKEL, ingen_kall, lambda _: None, les_kvote=_ingen_lesing)
    assert not hentelaas.laasfil(base).exists()


@pytest.mark.parametrize("kommandoen", ["lista", "maalingen"])
def test_demobasen_tar_ingen_laas_i_de_andre_kommandoene(stier, tmp_path, monkeypatch, kommandoen):
    """Story 8.57 (690, TH2 i gjennomgangen av del 3): ville feilet hvis
    --hent-boerslista eller målingen tok låsen før vernet mot demobasen."""
    _, base = stier
    monkeypatch.setattr(lagring_sqlite, "er_demobase", lambda _sti: True)
    if kommandoen == "maalingen":
        base = lagring_sqlite.BASE_STI
        assert not hentelaas.laasfil(base).exists()
    with pytest.raises(SystemExit) as slutt:
        if kommandoen == "maalingen":
            maalingen._kjoer(tmp_path, maalingen.Kvote())
        else:
            fp.hent_boerslista_kommando(
                base,
                (base.parent / "boerslista",),
                NOEKKEL,
                ingen_kall,
                _ingen_lesing,
                lambda: OEYEBLIKK_22_09,
                lambda _: None,
            )
    assert slutt.value.code == 1
    assert not hentelaas.laasfil(base).exists()


@pytest.mark.parametrize("fil", ["hjelp.md", "installasjon.md"])
def test_dokumentene_lover_ikke_hva_den_andre_henter(fil):
    """AK1 i gjennomgangen av 8.57 (gruppens svar 28.12 kl. 16:01): den som
    holder låsen, kan være målingen. Ville feilet hvis hjelpen eller
    installasjonen sa at den andre henter det som mangler, som i C2."""
    tekst = (ROT / "docs" / fil).read_text(encoding="utf-8")
    assert "ode 7" in tekst and not re.search(r"[Dd]en andre (hentingen )?henter", tekst)


def test_vinduet_sier_fra_naar_en_annen_henting_kjoerer():
    """Svar 4b: ville feilet hvis start.ps1 hadde en annen kode enn Python,
    eller sa «Kursene ble ikke hentet» når en annen henting kjører."""
    tekst = (ROT / "start" / "start.ps1").read_text(encoding="utf-8-sig")
    assert f"$KodeEnAnnenHenter = {KODEN}" in tekst
    linja = "Write-Host 'En annen henting kjører nå. Appen åpnes med det som er hentet før.'"
    assert tekst.count(linja) >= 1
    start = tekst.index("$kode = Kjoer-Steg 'Henter kursene, regner signalet og lager KI-tekst'")
    assert tekst.index("if ($kode -eq $KodeEnAnnenHenter) {", start) < tekst.index("Kursene ble ikke hentet.", start)


# C4–C7: vinduet over kl. 22 (AK2, svar 7 ja).

START_PS1 = ROT / "start" / "start.ps1"
HENTER_KVELDEN = "Kl. 22: henter dagens kurser"
# Rettet 28.12 (story 8.57, ECH2 i gjennomgangen av del 3): var den samme kommandoen
# som ved start. Webserveren kjører fra .venv, så uv skal ikke synkronisere da.
KVELDSKOMMANDOEN = "uv run --no-sync python src/fetch_prices.py"


def _start_ps1() -> str:
    return START_PS1.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def test_vinduet_venter_i_en_loekke_bare_i_den_ekte_versjonen():
    """C4: ville feilet hvis den ekte versjonen fortsatt ventet på webserveren
    uten å se på klokka, eller demoen fikk en løkke som henter."""
    tekst = _start_ps1()
    slutt = tekst[tekst.index("Snarvei-Og-Nettleser $Versjon") :]
    loekka = (
        "if ($Versjon -eq 'ekte') {\n"
        "    while (-not $server.WaitForExit(60000)) { Se-Etter-Kvelden }\n"
        "} else {\n"
        "    $server.WaitForExit()\n"
        "}\n"
    )
    assert loekka in slutt
    assert tekst.count("{ Se-Etter-Kvelden }") == 1 and tekst.count("function Se-Etter-Kvelden {") == 1


def test_hentingen_ved_start_etter_kl_22_er_kveldens():
    """C5: ville feilet hvis vinduet hentet en gang til samme kveld når appen
    ble startet kl. 22 eller senere."""
    tekst = _start_ps1()
    merket = "if ($naa.Hour -ge 22) { $script:KveldSjekket = $naa.ToString('yyyy-MM-dd') }"
    assert "$KveldSjekket = ''" in tekst
    assert tekst.index(merket) < tekst.index("$kode = Kjoer-Steg 'Henter kursene, regner signalet og lager KI-tekst'")


def test_kl_22_er_tidsgrensen_i_boersdag():
    """C5: ville feilet hvis vinduet så etter kvelden på et annet klokkeslett
    enn TIDSGRENSE."""
    import boersdag
    from test_dobbeltklikk import _funksjonen_i_start_ps1

    assert (boersdag.TIDSGRENSE.hour, boersdag.TIDSGRENSE.minute) == (22, 0)
    assert "$Naa.Hour -ge 22" in _funksjonen_i_start_ps1("Skal-Se-Etter-Kvelden")


@paa_windows
@pytest.mark.parametrize(
    ("naa", "sjekket", "ventet"),
    [
        ("2026-12-28T21:59:00", "", "False"),
        ("2026-12-28T22:00:00", "", "True"),
        ("2026-12-28T23:59:00", "2026-12-28", "False"),
        ("2026-12-29T00:30:00", "2026-12-28", "False"),
        ("2026-12-29T22:00:00", "2026-12-28", "True"),
    ],
    ids=["21_59", "22_00", "samme_dato", "etter_midnatt", "neste_dato"],
)
def test_kvelden_sjekkes_en_gang_per_dato_fra_kl_22(naa, sjekket, ventet):
    """C5: ville feilet hvis vinduet så etter kvelden før kl. 22, to ganger
    samme dato, etter midnatt, eller ikke neste dato når det står åpent."""
    from test_dobbeltklikk import _funksjonen_i_start_ps1, _powershell

    funksjonen = _funksjonen_i_start_ps1("Skal-Se-Etter-Kvelden")
    assert _powershell(funksjonen + f"\n[string](Skal-Se-Etter-Kvelden ([datetime]'{naa}') '{sjekket}')") == ventet


def _med_falsk_uv(tmp_path: Path, uv: str, skript: str) -> list[str]:
    """Skriptet i Windows PowerShell med uv.cmd fra testen først på PATH. Gir
    linjene i vinduet. Story 8.57 (694, TH6): TEMP og TMP er under tmp_path, og
    skriptet rydder de midlertidige filene sine."""
    falsk, temp = tmp_path / "falsk", tmp_path / "temp"
    falsk.mkdir()
    temp.mkdir()
    (falsk / "uv.cmd").write_text(f"@echo off\r\n{uv}\r\n", encoding="ascii")
    powershell = Path(os.environ["SYSTEMROOT"]) / "System32" / "WindowsPowerShell" / "v1.0" / "powershell.exe"
    svar = subprocess.run(
        [str(powershell), "-NoProfile", "-NonInteractive", "-Command", skript],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
        env={
            **os.environ,
            "PATH": f"{falsk}{os.pathsep}{os.environ['PATH']}",
            "TEMP": str(temp),
            "TMP": str(temp),
        },
        cwd=tmp_path,
    )
    assert svar.returncode == 0, svar.stdout + svar.stderr
    assert not list(temp.glob("*.tmp")), "de midlertidige filene ble ikke slettet"
    return svar.stdout.splitlines()


def _kodene_i_vinduet() -> str:
    """Kodene fra hentingen, slik de står i start.ps1."""
    return "\n".join(re.findall(r"^\$Kode\w+ = \d+$", _start_ps1(), re.M))


def test_kodene_i_vinduet_er_de_samme_som_i_hentingen():
    """Story 8.57 (C3): ville feilet hvis en av kodene i start.ps1 var en annen
    enn i fetch_prices.py."""
    assert _kodene_i_vinduet().splitlines() == [
        f"$KodeEnAnnenHenter = {fp.KODE_EN_ANNEN_HENTER}",
        f"$KodeBareIndeksen = {fp.KODE_BARE_INDEKSEN}",
        f"$KodeBareTattInn = {fp.KODE_BARE_TATT_INN}",
    ]


def _se_etter(naa: str, ferdig: bool, kode: int, ganger: int = 2, feiler: bool = False) -> list[str]:
    """Se-Etter-Kvelden med klokka stilt og falske Dagen-Er-Ferdig og
    Kjoer-Steg. Gir linjene vinduet skriver, og til slutt tellingene."""
    from test_dobbeltklikk import _funksjonen_i_start_ps1, _powershell

    sjekken = "throw 'nei'" if feiler else f"return {'$true' if ferdig else '$false'}"
    stubber = (
        f"function Get-Date {{ [datetime]'{naa}' }}\n"
        "$KveldSjekket = ''\n$sjekker = 0\n$hentinger = @()\n$Logg = 'C:\\logg\\start.log'\n"
        + _kodene_i_vinduet()
        + "\n"
        f"function Dagen-Er-Ferdig {{ $script:sjekker++; {sjekken} }}\n"
        f'function Kjoer-Steg([string]$Tekst, [string]$Kommando) {{ $script:hentinger += "$Tekst|$Kommando"; return {kode} }}\n'
    )
    funksjonene = _funksjonen_i_start_ps1("Skal-Se-Etter-Kvelden") + _funksjonen_i_start_ps1("Se-Etter-Kvelden")
    kall = "\n".join(["Se-Etter-Kvelden"] * ganger)
    slutt = '\nWrite-Host "SJEKKER $sjekker"\nWrite-Host "HENTINGER $($hentinger -join \';\')"\nWrite-Host "SJEKKET $KveldSjekket"'
    return _powershell(stubber + funksjonene + kall + slutt).splitlines()


@paa_windows
def test_foer_kl_22_skjer_ingenting():
    """C5: ville feilet hvis vinduet sjekket eller hentet før kl. 22."""
    # _powershell stripper utskriften, så den siste linja mister mellomrommet.
    assert _se_etter("2026-12-28T21:59:00", ferdig=False, kode=0) == ["SJEKKER 0", "HENTINGER ", "SJEKKET"]


@paa_windows
def test_en_ferdig_dag_hentes_ikke():
    """C5: ville feilet hvis vinduet hentet når dagen_ferdig.py sa FERDIG,
    eller sjekket mer enn én gang samme dato."""
    assert _se_etter("2026-12-28T22:01:00", ferdig=True, kode=0) == ["SJEKKER 1", "HENTINGER ", "SJEKKET 2026-12-28"]


@paa_windows
def test_en_dag_som_mangler_hentes_en_gang_og_siden_lastes_paa_nytt():
    """C5 og C6: ville feilet hvis vinduet hentet mer enn én gang samme dato,
    synkroniserte pakkene mens appen kjører, eller ikke sa at siden må lastes
    på nytt."""
    linjer = _se_etter("2026-12-28T22:01:00", ferdig=False, kode=0)
    assert linjer == [
        "Last siden på nytt i nettleseren.",
        "SJEKKER 1",
        f"HENTINGER {HENTER_KVELDEN}|{KVELDSKOMMANDOEN}",
        "SJEKKET 2026-12-28",
    ]


@paa_windows
def test_en_henting_som_feiler_proeves_ikke_igjen_samme_dato():
    """C5 og C6: ville feilet hvis vinduet prøvde igjen samme dato, når
    kveldsjobben gjør nye forsøk, eller ikke sa hvor loggfila er."""
    linjer = _se_etter("2026-12-28T22:01:00", ferdig=False, kode=1)
    assert linjer[0] == "Dagens kurser ble ikke hentet nå. Loggfila: C:\\logg\\start.log"
    assert linjer[1:] == [
        "SJEKKER 1",
        f"HENTINGER {HENTER_KVELDEN}|{KVELDSKOMMANDOEN}",
        "SJEKKET 2026-12-28",
    ]


@paa_windows
@pytest.mark.parametrize("kode", [3, 4])
def test_bare_indeksen_eller_en_ny_aksje_mangler_om_kvelden(kode):
    """Story 8.57 (C3, gruppens svar 28.12 kl. 12:22): kursene er hentet. Ville
    feilet hvis vinduet sa «ble ikke hentet», eller ikke at siden må lastes
    på nytt."""
    linjer = _se_etter("2026-12-28T22:01:00", ferdig=False, kode=kode)
    assert linjer[:2] == ["Last siden på nytt i nettleseren.", "SJEKKER 1"]


def test_bare_indeksen_eller_en_ny_aksje_mangler_ved_start():
    """Story 8.57 (C3): ville feilet hvis vinduet sa «Kursene ble ikke hentet»
    ved kode 3 eller 4 når appen startes."""
    tekst = _start_ps1()
    linja = 'elseif ($kode -notin 0, $KodeBareIndeksen, $KodeBareTattInn) { Write-Host "Kursene ble ikke hentet.'
    assert tekst.count(linja) == 1 and tekst.count('"Kursene ble ikke hentet.') == 1


@paa_windows
def test_en_annen_henting_om_kvelden():
    """Svar 4b: ville feilet hvis vinduet sa «ble ikke hentet» når
    kveldsjobben henter samtidig."""
    linjer = _se_etter("2026-12-28T22:16:00", ferdig=False, kode=7)
    assert linjer[0] == "En annen henting kjører nå. Last siden på nytt i nettleseren når den er ferdig."


@paa_windows
def test_en_feil_i_sjekken_stopper_ikke_appen():
    """C4: ville feilet hvis en uventet feil om kvelden gikk til trap og
    stoppet webserveren, eller vinduet prøvde igjen samme dato."""
    linjer = _se_etter("2026-12-28T22:01:00", ferdig=False, kode=0, feiler=True)
    assert linjer == [
        "Dagens kurser ble ikke hentet nå. Loggfila: C:\\logg\\start.log",
        "SJEKKER 1",
        "HENTINGER ",
        "SJEKKET 2026-12-28",
    ]


@paa_windows
@pytest.mark.parametrize(
    ("svaret", "ventet"),
    [
        ("echo FERDIG 2026-12-28: alt er der.\r\nexit /b 0", "True"),
        ("echo FERDIG 2026-12-28: alt er der.\r\nexit /b 1", "False"),
        ("echo Boersdagen mangler 1: KI-tekst EQNR.\r\nexit /b 1", "False"),
        ("echo ferdig 2026-12-28\r\nexit /b 0", "False"),
        # Story 8.57 (691, TH3): nøyaktig én linje, som i kveldshenting.ps1.
        ("echo FERDIG 2026-12-28: en.\r\necho FERDIG 2026-12-28: to.\r\nexit /b 0", "False"),
    ],
    ids=["ferdig", "ferdig_kode_1", "mangler", "smaa_bokstaver", "to_linjer"],
)
def test_dagen_er_ferdig_leser_sjekken_som_kveldsjobben(tmp_path, svaret, ventet):
    """C5: ville feilet hvis vinduet regnet dagen som ferdig uten kode 0 og en
    linje som begynner med FERDIG og datoen (som kveldshenting.ps1), kjørte
    sjekken med synkronisering, eller viste utskriften i vinduet i stedet for
    i loggfila."""
    from test_dobbeltklikk import _funksjonen_i_start_ps1

    logg = tmp_path / "data" / "start.log"
    funksjonene = "\n".join(_funksjonen_i_start_ps1(n) for n in ("Ny-Datamappe", "Les-Delt", "Dagen-Er-Ferdig"))
    skript = f"$ErrorActionPreference = 'Stop'\n$Logg = '{logg}'\n{funksjonene}\n[string](Dagen-Er-Ferdig)"
    linjer = _med_falsk_uv(tmp_path, f'echo %*>"%~dp0kall.txt"\r\n{svaret}', skript)
    assert linjer == [ventet]
    assert (tmp_path / "falsk" / "kall.txt").read_text(
        encoding="ascii"
    ).strip() == "run --no-sync python src/dagen_ferdig.py"
    innhold = logg.read_text(encoding="utf-8")
    assert "uv run --no-sync python src/dagen_ferdig.py (kode " in innhold


@paa_windows
def test_dagen_er_ferdig_gir_seg_etter_grensen(tmp_path):
    """Story 8.59 (686, ECH3 i gjennomgangen av del 3, D1): den falske uv skriver
    FERDIG med en gang, men er først ferdig etter rundt 9 sekunder, og grensen er 2.
    Ville feilet hvis vinduet ventet på en sjekk som henger, regnet dagen som ferdig,
    lot sjekken eller prosessene under den kjøre videre, eller ikke sa det i loggfila."""
    from test_dobbeltklikk import _funksjonen_i_start_ps1

    logg = tmp_path / "data" / "start.log"
    funksjonene = "\n".join(_funksjonen_i_start_ps1(n) for n in ("Ny-Datamappe", "Les-Delt", "Dagen-Er-Ferdig"))
    skript = f"$ErrorActionPreference = 'Stop'\n$Logg = '{logg}'\n{funksjonene}\n[string](Dagen-Er-Ferdig 2)"
    uv = (
        'echo FERDIG 2026-12-28: alt er der.\r\nping -n 10 127.0.0.1 >nul\r\necho svarte>"%~dp0svarte.txt"\r\nexit /b 0'
    )
    start = time.monotonic()
    assert _med_falsk_uv(tmp_path, uv, skript) == ["False"]
    assert "svarte ikke innen 2 sekunder" in logg.read_text(encoding="utf-8")
    time.sleep(max(0.0, 12 - (time.monotonic() - start)))
    assert not (tmp_path / "falsk" / "svarte.txt").exists(), "den falske uv ble ikke stoppet"


def test_grensen_for_sjekken_er_120_sekunder_og_hentingen_har_ingen():
    """D1 (gruppens svar 28.12 kl. 16:14): ville feilet hvis grensen var en
    annen enn -Sjekkgrense i kveldshenting.ps1, eller Kjoer-Steg fikk en
    grense: en henting som stoppes midt i, kan ha brukt kall uten å lagre."""
    from test_dobbeltklikk import _funksjonen_i_start_ps1

    assert "[int]$Sjekkgrense = 120," in _kode(JOBBEN)
    assert _funksjonen_i_start_ps1("Dagen-Er-Ferdig").startswith("function Dagen-Er-Ferdig([int]$Sekunder = 120) {")
    assert "$prosess.WaitForExit()" in _funksjonen_i_start_ps1("Kjoer-Steg")


@paa_windows
@pytest.mark.parametrize(
    ("koden", "linjene"),
    [
        (0, [f"{HENTER_KVELDEN} … ferdig", "Last siden på nytt i nettleseren."]),
        (3, [f"{HENTER_KVELDEN} … ferdig, men hovedindeksen mangler", "Last siden på nytt i nettleseren."]),
        (
            7,
            [
                f"{HENTER_KVELDEN} … stoppet: en annen henting kjører",
                "En annen henting kjører nå. Last siden på nytt i nettleseren når den er ferdig.",
            ],
        ),
    ],
)
def test_kvelden_hele_veien_med_en_falsk_uv(tmp_path, koden, linjene):
    """Story 8.57 (692, TH4 i gjennomgangen av del 3): funksjonene i start.ps1
    som de er, med klokka stilt og en falsk uv. Ville feilet hvis koden fra
    hentingen ikke kom fram til Se-Etter-Kvelden, eller sjekken og hentingen
    ble kjørt mer enn én gang eller i feil rekkefølge."""
    from test_dobbeltklikk import _funksjonen_i_start_ps1

    navnene = (
        "Ny-Datamappe",
        "Les-Delt",
        "Kjoer-Steg",
        "Dagen-Er-Ferdig",
        "Skal-Se-Etter-Kvelden",
        "Se-Etter-Kvelden",
    )
    klokka = (
        "function Get-Date([string]$Format) { $naa = [datetime]'2026-12-28T22:01:00'; "
        "if ($Format) { return $naa.ToString($Format) }; return $naa }\n"
    )
    skript = (
        f"$ErrorActionPreference = 'Stop'\n$KveldSjekket = ''\n$Logg = '{tmp_path / 'data' / 'start.log'}'\n"
        + _kodene_i_vinduet()
        + "\n"
        + klokka
        + "\n".join(_funksjonen_i_start_ps1(navn) for navn in navnene)
        + "\nSe-Etter-Kvelden\nSe-Etter-Kvelden"
    )
    uv = f'echo %*>>"%~dp0kall.txt"\r\nif "%4"=="src/dagen_ferdig.py" exit /b 1\r\nexit /b {koden}'
    assert _med_falsk_uv(tmp_path, uv, skript) == linjene
    kallene = (tmp_path / "falsk" / "kall.txt").read_text(encoding="ascii").split("\n")
    assert [kall.strip() for kall in kallene if kall.strip()] == [
        "run --no-sync python src/dagen_ferdig.py",
        KVELDSKOMMANDOEN.removeprefix("uv "),
    ]


def test_webserveren_starter_ingen_henting():
    """C7 (AD-10): ville feilet hvis src/app.py importerte fetch_prices eller
    subprocess, eller startet en prosess."""
    kilden = (ROT / "src" / "app.py").read_text(encoding="utf-8")
    assert not re.search(r"^\s*(import|from)\s+(fetch_prices|subprocess|hentelaas)\b", kilden, re.M)
    assert "Popen" not in kilden and "os.system" not in kilden


# Gjennomgangen av del 3, svaret 27.12 kl. 22:47 (regel 25): BL1 og ECH1.


@paa_windows
@pytest.mark.parametrize(
    ("koden", "ventet"),
    [
        (0, "ferdig"),
        (1, "feilet"),
        # Story 8.57 (C3, gruppens svar 28.12 kl. 12:22).
        (3, "ferdig, men hovedindeksen mangler"),
        (4, "ferdig"),
        (7, "stoppet: en annen henting kjører"),
    ],
)
def test_kjoer_steg_sier_ikke_feilet_naar_en_annen_henting_kjoerer(tmp_path, koden, ventet):
    """BL1: ville feilet hvis vinduet skrev «… feilet» foran beskjeden ved
    kode 7, så en vanlig dobbeltstart så ut som en feil.

    Rettet 28.12 (story 8.57, C1, gruppens svar kl. 12:22): kode 7 var «venter på
    en annen henting», men hentingen stopper og venter ikke."""
    from test_dobbeltklikk import _funksjonen_i_start_ps1

    logg = tmp_path / "data" / "start.log"
    funksjonene = "\n".join(_funksjonen_i_start_ps1(n) for n in ("Ny-Datamappe", "Les-Delt", "Kjoer-Steg"))
    skript = (
        f"$ErrorActionPreference = 'Stop'\n$Logg = '{logg}'\n{_kodene_i_vinduet()}\n{funksjonene}\n"
        "$kode = Kjoer-Steg 'Henter' 'uv run python src/fetch_prices.py'\nWrite-Host \"KODE $kode\""
    )
    linjer = _med_falsk_uv(tmp_path, f"exit /b {koden}", skript)
    assert linjer == [f"Henter … {ventet}", f"KODE {koden}"]


def _legg_inn_natt(tmp_path: Path, kveldsskriptet: bytes):
    """legg-inn-nattkjoeringen.ps1 i en kopi med den falske Register-ScheduledTask,
    som i testen over. Gir svaret og fila den falske skriver til."""
    tekst = NATT_LEGG_INN.read_text(encoding="utf-8-sig")
    hoved, jobb = tmp_path / "hoved", tmp_path / "jobb"
    (hoved / "start").mkdir(parents=True)
    (jobb / "start").mkdir(parents=True)
    (jobb / "start" / "kveldshenting.ps1").write_bytes(kveldsskriptet)
    kopi = hoved / "start" / "legg-inn-nattkjoeringen.ps1"
    kopi.write_text(tekst.replace("Register-ScheduledTask ", "Registrer-Falsk "), encoding="utf-8-sig")
    assert "Register-ScheduledTask" not in kopi.read_text(encoding="utf-8-sig")
    ut = tmp_path / "jobben.json"
    falsk = (
        f"function Registrer-Falsk {{ 'lagt inn' | Set-Content -LiteralPath '{ut}' }}\n"
        "function Register-ScheduledTask { throw 'Den ekte Register-ScheduledTask skal aldri kalles.' }\n"
        "foreach ($n in 'Registrer-Falsk', 'Register-ScheduledTask') {\n"
        "  if ((Get-Command $n -ErrorAction SilentlyContinue).CommandType -ne 'Function') { Write-Output \"IKKE FALSK: $n\"; exit 9 }\n"
        "}\n"
    )
    powershell = Path(os.environ["SYSTEMROOT"]) / "System32" / "WindowsPowerShell" / "v1.0" / "powershell.exe"
    svar = subprocess.run(
        [
            str(powershell),
            "-NoProfile",
            "-NonInteractive",
            "-ExecutionPolicy",
            "Bypass",
            "-Command",
            falsk + f"& '{kopi}' -Arbeidskopi '{jobb}' -FoersteDato 2026-12-28",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
    )
    assert svar.returncode != 9 and "IKKE FALSK" not in svar.stdout, svar.stdout + svar.stderr
    return svar, ut


@paa_windows
def test_nattjobben_legges_ikke_inn_naar_kveldsskriptet_ikke_kjenner_natt(tmp_path):
    """ECH1: ville feilet hvis nattjobben ble lagt inn mens kveldsskriptet i
    arbeidskopien er fra før -Natt, så første natt stopper uten logg."""
    gammelt = JOBBEN.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    linja = "    [switch]$Natt,\n"
    assert gammelt.count(linja) == 1
    svar, ut = _legg_inn_natt(tmp_path, gammelt.replace(linja, "").encode("utf-8-sig"))
    assert svar.returncode == 1, svar.stdout + svar.stderr
    assert "kjenner ikke -Natt ennå" in svar.stdout and "Ingen jobb er lagt inn." in svar.stdout
    assert not ut.exists()


@paa_windows
def test_nattjobben_legges_inn_naar_kveldsskriptet_kjenner_natt(tmp_path):
    """ECH1: ville feilet hvis sjekken stoppet også et kveldsskript med -Natt."""
    svar, ut = _legg_inn_natt(tmp_path, JOBBEN.read_bytes())
    assert svar.returncode == 0, svar.stdout + svar.stderr
    assert ut.read_text(encoding="utf-8-sig").strip() == "lagt inn"
