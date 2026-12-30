"""Story 9.33: jobben for dobbeltklikket i CI tåler køen for macOS.

Spesifikasjonen: _bmad-output/implementation-artifacts/
spec-9-33-grensen-for-macos-jobben.md. Testene leser bare
.github/workflows/tester.yml.
"""

import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
CI = ROT / ".github" / "workflows" / "tester.yml"


def _jobben(navn: str) -> str:
    """Teksten for én jobb, til neste jobb."""
    etter = CI.read_text(encoding="utf-8").split(f"\n  {navn}:\n", 1)[1]
    return re.split(r"\n  [a-z0-9_-]+:\n", etter, maxsplit=1)[0]


def _grensen(jobb: str) -> int:
    """Grensen for hele jobben: timeout-minutes med fire mellomrom foran."""
    treff = re.findall(r"(?m)^    timeout-minutes: (\d+)$", jobb)
    assert len(treff) == 1, treff
    return int(treff[0])


def _stegene(jobb: str) -> list[str]:
    return re.split(r"(?m)^      - name: ", jobb.split("\n    steps:\n", 1)[1])[1:]


def test_jobben_for_dobbeltklikket_har_45_minutter():
    """Ville feilet hvis jobben hadde 15 minutter igjen, så en macOS-jobb som
    står i kø for en maskin, ble avbrutt uten at et steg startet."""
    assert _grensen(_jobben("dobbeltklikk")) == 45


def test_hvert_steg_har_hoeyst_10_minutter():
    """Ville feilet hvis et steg i jobben sto uten egen grense, eller hadde
    mer enn 10 minutter. Da kunne en start eller en henting som henger, holdt
    på til grensen for hele jobben."""
    stegene = _stegene(_jobben("dobbeltklikk"))
    assert len([s for s in stegene if re.search(r"(?m)^        run: ", s)]) >= 8, [s.splitlines()[0] for s in stegene]
    for steg in stegene:
        treff = re.findall(r"(?m)^        timeout-minutes: (\d+)$", steg)
        assert len(treff) == 1 and int(treff[0]) <= 10, steg.splitlines()[0]


def test_stegene_paa_mac_faar_plass_innenfor_grensen():
    """Ville feilet hvis stegene som kjører på macOS, til sammen kunne bruke
    så mye av grensen for jobben at mindre enn 15 minutter var igjen til køen."""
    jobb = _jobben("dobbeltklikk")
    paa_mac = []
    for steg in _stegene(jobb):
        hvis = re.search(r"(?m)^        if: (.+)$", steg)
        if hvis and "Windows" in hvis.group(1) and "macOS" not in hvis.group(1):
            continue
        grense = re.search(r"(?m)^        timeout-minutes: (\d+)$", steg)
        assert grense, "steget har ingen egen grense: " + steg.splitlines()[0]
        paa_mac.append(int(grense.group(1)))
    assert paa_mac, "ingen steg kjører på macOS"
    assert _grensen(jobb) - sum(paa_mac) >= 15, paa_mac


def test_de_andre_jobbene_har_sin_egen_grense():
    """Ville feilet hvis grensen for pytest eller docker ble hevet sammen med
    den for dobbeltklikket. De står ikke i kø for macOS. Story 8.41 (gruppens
    svar 08.12 kl. 20:02): pytest-jobben har 25 minutter, fordi suiten tok om
    lag 12 min 50 s på main og ble avbrutt ved 15 på grenen for 8.41, og
    testen het før test_de_andre_jobbene_har_15_minutter_som_foer. Docker har
    15 som før.

    Rettet 2026-12-30 (gruppens svar kl. 20:00): pytest-jobben har 40
    minutter. Den tok om lag 23 minutter for PR #271 og #272, og ble avbrutt
    ved 25 på main for a5d70812. Var 25."""
    assert _grensen(_jobben("pytest")) == 40
    assert _grensen(_jobben("docker")) == 15


def test_kommentaren_sier_hvorfor_og_at_det_ikke_er_bevist():
    """Ville feilet hvis grensen sto uten kommentaren om køen, eller
    kommentaren ikke sa at virkningen ikke er bevist. Testen leser ordene i
    kommentaren rett over grensen, ikke om resten av den stemmer."""
    jobb = _jobben("dobbeltklikk")
    foer = jobb.split("    timeout-minutes: 45\n", 1)[0]
    assert "Story 9.33" in foer and "koe" in foer and "ikke bevist" in foer


def test_stegene_med_pipefail_sender_ikke_curl_rett_inn_i_grep_q():
    """Story 8.35 (gruppens svar 08.12 kl. 11:00): «Start demoen på Mac»
    feilet på hver kjøring av grenen, med 200 fra forsiden og demoen oppe.
    Steget har `shell: bash`, som setter pipefail, og `curl … | grep -q`
    feiler da når grep slutter å lese før curl har skrevet hele siden: curl
    får SIGPIPE. Med 18 aksjer ble forsiden stor nok til at det skjedde hver
    gang på Mac. Siden hentes derfor til en fil først, og grep leser fila."""
    tekst = (ROT / ".github" / "workflows" / "tester.yml").read_text(encoding="utf-8")
    steg = re.split(r"\n      - name: ", tekst)
    med_pipefail = [s for s in steg if re.search(r"\n        shell: bash\n", s)]
    assert med_pipefail
    for s in med_pipefail:
        navn = s.splitlines()[0]
        assert not re.search(r"curl[^|\n]*\|\s*grep -q", s), navn


def test_ingen_steg_sender_curl_rett_inn_i_grep_q():
    """Story 8.57 (514): ville feilet hvis et steg i en av jobbene sendte curl
    rett inn i grep -q, som kan slutte å lese før curl har skrevet hele siden."""
    kode = "\n".join(
        linje
        for linje in (ROT / ".github" / "workflows" / "tester.yml").read_text(encoding="utf-8").splitlines()
        if not linje.strip().startswith("#")
    )
    assert not re.findall(r"curl[^|\n]*\|\s*grep -q", kode)
