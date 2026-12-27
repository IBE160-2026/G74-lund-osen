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
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

from test_docker import ROT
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


def _tre_commits(tmp_path: Path, a_endret: bool = False) -> dict[str, Path | str]:
    """origin, hovedkopien og jobbens arbeidskopi, som _oppsett i
    test_kveldshenting.py, men med tre commiter: A i forgårs kl. 12, B i går
    kl. 12 og C nå. Arbeidskopien står løsrevet på C. Med a_endret har A en
    annen kveldshenting.ps1 enn B og C, så utsjekken av A endrer skriptet."""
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
