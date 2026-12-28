"""Story 8.47: installasjonen uten hjelp (gruppens svar 13.12 kl. 21:55 og
14.12 kl. 00:12, 00:13 og 00:28, spesifikasjonen
spec-8-47-installasjonen-uten-hjelp.md).

Ingen spørsmål fra dobbeltklikket til appen er åpen, utenom nøkkelen fra
EODHD, og ingen pause utenom etter en feil. uv, snarveien, Ollama og Gemma
kommer uten valg. Ollama hentes som zip-fila og pakkes ut i brukermappa,
ollama serve startes uten vindu, og Gemma hentes med framdrift i vanlige ord.
Ledig plass sjekkes før noe hentes. Nettleseren åpnes på
http://ose-signal.localhost:8000, og lenken «Trykk her for å åpne OSE Signal»
står etter den.

Skriptene leses der det holder. KI-installasjonen og snarveien prøves med
PowerShell på Windows, med en falsk zip-fil og en falsk Ollama på 127.0.0.1 i
testen, og en falsk ollama i tmp_path. Ingenting installeres, ingen modell
hentes, og ingen kall går ut (AD-8). Vertsnavnet prøves med Flask og med
waitress i testen.
"""

import http.client
import io
import json
import logging
import os
import re
import subprocess
import sys
import threading
import time
import zipfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

import app as app_modul
from dokumentene import installasjonen
from test_dobbeltklikk import _bash, _kode
from test_snarveien_foer_nettleseren_3_7 import POWERSHELL, _ps, _rot
from test_vis_meg_rundt_8_26 import ekte, klient, mal  # noqa: F401 (fixtures)

ROT = Path(__file__).resolve().parent.parent
START = ROT / "start"
PS1 = START / "start.ps1"
SH = START / "start.sh"
KI = START / "ki-modell.ps1"
SNARVEI = START / "snarvei.ps1"
README = ROT / "README.md"
HJELP = ROT / "docs" / "hjelp.md"
CI = ROT / ".github" / "workflows" / "tester.yml"
WINDOWS = pytest.mark.skipif(
    os.name != "nt" or POWERSHELL is None, reason="KI-installasjonen og snarveien er for Windows"
)

# Gruppens tekster 14.12 kl. 00:12, ordrett.
LENKEN = "Trykk her for å åpne OSE Signal"
# Gruppens svar 14.12 kl. 01:22, ordrett: det gamle konsollvinduet, der lenken
# ikke kan trykkes på. Den eneste linja i vinduet med adressen.
GAMLE_VINDUET = "OSE Signal åpnes i nettleseren. Åpnet den seg ikke, skriv ose-signal.localhost:8000 i adresselinja."
TILLATELSEN = "Windows kan spørre om tillatelse. Trykk Ja for å fortsette."
# Gruppens setning 14.12 kl. 00:28, ordrett.
MAC_SETNINGEN = (
    "Gemma hentes automatisk på Windows. På Mac virker appen uten KI-tekst, eller med en egen nøkkel "
    "til en KI-tjeneste (se API-nøkler)."
)
ADRESSEN = "http://ose-signal.localhost:8000"
# Regel 21: hardt mellomrom foran %.
HARDT = "\u00a0"
SENERE = "Appen starter uten KI-tekst. KI-teksten kommer når Gemma er klar, og neste start prøver igjen."
INNLEDNINGEN = (
    "KI-teksten på aksjesidene skrives av Gemma, en gratis språkmodell som kjører på denne maskinen. "
    "Ollama og Gemma installeres nå, i bakgrunnen, og ingenting sendes ut."
)
HENTER_OLLAMA = (
    "Henter Ollama, programmet Gemma kjører i. Det legges i brukermappa di og trenger ikke administratorrettigheter."
)
# Tillegget 14.12 kl. 01:44 (rådet anbefalte det), ordrett: boksen før
# nettleseren åpner EODHD, spørsmålet rett under, og takke-setningen. Den
# erstatter linjene om nøkkelen fra svarene kl. 00:12 og 01:08.
# Gruppens svar 14.12 kl. 18:35 (installasjonstesten, rådet anbefalte det):
# forklaringen om nøkkelen står først, så linja om at nettleseren åpner
# eodhd.com om 15 sekunder, og nettleseren åpnes etter pausen.
PAUSELINJA = "Nettleseren åpner eodhd.com om 15 sekunder."
_BOKSEN = (
    "1. Lag en gratis konto, eller logg inn. 2. Kopier «API token» med "
    "kopiknappen på https://eodhd.com/cp/dashboard. 3. KOM TILBAKE TIL DETTE VINDUET og lim inn nøkkelen: "
    "høyreklikk eller {}, og trykk Enter. " + PAUSELINJA
)
# Svaret 14.12 kl. 02:05 (spørsmål 11): Cmd+V på Mac.
BOKSEN = {PS1: _BOKSEN.format("Ctrl+V"), SH: _BOKSEN.format("Cmd+V")}
DASHBORDET = "https://eodhd.com/cp/dashboard"
TAKK_SLUTT = "Du trenger ikke gjøre noe. OSE Signal åpnes av seg selv i nettleseren når den er klar."
# Tiden første gang står i én konstant per skript. Svaret 14.12 kl. 18:35:
# «ca. 8 minutter» (7 målt, pluss ca. 1 minutt for kursene). På Mac uten
# Gemma (svaret kl. 00:28).
TAKK = {
    PS1: "Takk! Nøkkelen er lagret. Nå installeres språkmodellen Gemma og resten av appen. "
    f"Første gang tar det $FoersteGangTid. {TAKK_SLUTT}",
    SH: f"Takk! Nøkkelen er lagret. Nå installeres resten av appen. Første gang tar det $FOERSTE_GANG_TID. {TAKK_SLUTT}",
}
TIDEN = {PS1: "$FoersteGangTid = 'ca. 8 minutter'", SH: "FOERSTE_GANG_TID='ca. 8 minutter'"}
# Svaret 14.12 kl. 02:05 (spørsmål 12): Gemma bare når Gemma faktisk
# installeres. Windows uten Gemma får setningen fra Mac.
TAKK_UTEN_GEMMA = TAKK[SH].replace("$FOERSTE_GANG_TID", "$FoersteGangTid")
TAKK_LINJA = {
    PS1: f'if (Ki-HenterGemma $ki) {{ Write-Host "{TAKK[PS1]}" }} else {{ Write-Host "{TAKK_UTEN_GEMMA}" }}',
    SH: f'echo "{TAKK[SH]}"',
}
SPOERSMAALET = {
    PS1: ["$sikker = Read-Host 'Lim inn nøkkelen her og trykk Enter' -AsSecureString"],
    SH: ["printf '%s' \"Lim inn nøkkelen her og trykk Enter: \"", "les_noekkel"],
}
# Svaret kl. 18:35: pausen på 15 sekunder før nettleseren åpner eodhd.com,
# bare når nettleseren faktisk åpnes, så testene og CI ikke venter.
AAPNE = {
    PS1: "if ($env:OSE_START_UTEN_NETTLESER -ne '1') { Start-Sleep -Seconds $PauseFoerEodhd; "
    "Start-Process 'https://eodhd.com/cp/dashboard' }",
    SH: 'aapne_etter_pause "https://eodhd.com/cp/dashboard"',
}
PAUSEN = {PS1: "$PauseFoerEodhd = 15", SH: "PAUSE_FOER_EODHD=15"}


# T2 (gruppens svar 14.12, «Sjekk med /api/user»): nøkkelen sjekkes med
# /api/user før den lagres. Ved 401 eller 403 står gruppens linje, ordrett, og
# vinduet spør igjen uten å lagre. Kan den ikke sjekkes (uten nett, tidsavbrudd
# eller en annen feil), lagres den som før, og vinduet sier det kort.
AVVIST = "EODHD godtok ikke nøkkelen. Lim den inn på nytt."
USJEKKET = "Nøkkelen kunne ikke sjekkes hos EODHD nå, så den lagres uten sjekk."
LOEKKA = {PS1: "while ($true) {", SH: "while :; do"}
SJEKKEN = {
    PS1: ["$sjekk = Sjekk-Noekkel $noekkel", "if ($sjekk -ne 5) { break }", f"Write-Host '{AVVIST}'"],
    SH: ['sjekk_noekkel "$noekkel"', "sjekk=$?", '[ "$sjekk" = 5 ] || break', f'echo "{AVVIST}"'],
}
ETTER_LOEKKA = {
    PS1: ["}", f"if ($sjekk -ne 0) {{ Write-Host '{USJEKKET}' }}"],
    SH: ["done", f'[ "$sjekk" = 0 ] || echo "{USJEKKET}"'],
}


def _venter_paa_tast(linjer: list[str]) -> list[str]:
    return [l for l in linjer if re.search(r"\bRead-Host\b|Les-Med-Frist|ReadKey|\[Console\]::ReadLine|\bread\b", l)]


def _meldingene(sti: Path) -> list[str]:
    """Linjene som skriver noe i vinduet."""
    return [l for l in _kode(sti) if re.search(r"\b(Write-Host|Read-Host|Stopp|Ki-Senere|echo|stopp|printf)\b", l)]


class TestIngenSpoersmaal:
    """AK1: ingen spørsmål som venter på et tastetrykk før appen er åpen."""

    def test_start_ps1_venter_bare_paa_noekkelen_og_etter_en_feil(self):
        """Ville feilet hvis start.ps1 fortsatt spurte om uv, eller et nytt
        spørsmål ventet på et tastetrykk."""
        assert _venter_paa_tast(_kode(PS1)) == [
            "if (-not $SvarJa) { [void](Read-Host 'Trykk Enter for å lukke vinduet') }",
            "$sikker = Read-Host 'Lim inn nøkkelen her og trykk Enter' -AsSecureString",
        ]

    def test_start_sh_venter_bare_paa_noekkelen_og_etter_en_feil(self):
        """Ville feilet hvis start.sh fortsatt spurte om uv."""
        assert _venter_paa_tast(_kode(SH)) == [
            'read -r -p "Trykk Enter for å lukke vinduet. " _',
            # Tillegget kl. 01:44: ett tegn om gangen, med stjerner.
            "while IFS= read -r -s -n1 tegn; do",
            # BL11 (ec20eef4): resten av en escape-sekvens, som «[200~» fra
            # «bracketed paste», leses inne i les_noekkel og tas ikke med.
            "while IFS= read -r -s -n1 tegn; do",
        ]

    @pytest.mark.parametrize("sti", [KI, SNARVEI])
    def test_ki_og_snarveien_spoer_ikke(self, sti):
        """Ville feilet hvis KI-installasjonen hadde menyen med 1, 2 og 3,
        valg 2 med egen nøkkel, eller snarveien spurte, eller en av dem brukte
        fristen fra frist.ps1."""
        kode = _kode(sti)
        assert _venter_paa_tast(kode) == []
        tekst = "\n".join(kode)
        for borte in (
            "frist.ps1",
            "Svar-Frist",
            "Skriv 1, 2 eller 3",
            "Ki-EgenNoekkel",
            "OSE_START_SVAR_KI",
            "OSE_START_SVAR_SNARVEI",
            "Skriv j",
            "Lage snarveien",
            "Skal den starte denne kopien",
            "når du har svart",
        ):
            assert borte not in tekst, borte

    def test_frist_ps1_er_borte(self):
        """Ville feilet hvis fila med fristen på 30 sekunder fortsatt fantes,
        eller et skript viste til den."""
        assert not (START / "frist.ps1").exists()
        for fil in START.iterdir():
            assert "frist.ps1" not in fil.read_text(encoding="utf-8-sig"), fil

    def test_startfilene_har_ingen_pause(self):
        """Ville feilet hvis en startfil i rota ventet med pause eller set /p."""
        for fil in (f for f in ROT.glob("Start*") if f.is_file()):
            tekst = fil.read_text(encoding="utf-8").lower()
            assert "pause" not in tekst and "set /p" not in tekst and "read " not in tekst, fil


@pytest.mark.parametrize("sti", [PS1, SH])
def test_uv_installeres_uten_spoersmaal(sti):
    """AK2. Ville feilet hvis vinduet spurte før uv ble installert, eller
    testene ikke kunne stoppe installasjonen før den starter."""
    tekst = "\n".join(_kode(sti))
    installasjon = {
        PS1: 'powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"',
        SH: "curl -LsSf https://astral.sh/uv/install.sh | sh",
    }[sti]
    vakt = {
        PS1: "if ($env:OSE_START_UTEN_INSTALLASJON -eq '1') {",
        SH: 'if [ "${OSE_START_UTEN_INSTALLASJON:-}" = "1" ]; then',
    }[sti]
    linja = "uv er ikke installert, så den installeres nå med den offisielle installasjonen fra astral.sh, i brukermappa di."
    assert "Installere uv nå?" not in tekst and "skriv j" not in tekst.lower()
    assert tekst.index("Appen trenger uv") < tekst.index(vakt) < tekst.index(linja) < tekst.index(installasjon)
    assert "uv er ikke installert, og OSE_START_UTEN_INSTALLASJON=1 lar ikke vinduet installere den." in tekst


class TestNoekkelen:
    """AK10 etter tillegget 14.12 kl. 01:44: boksen med de tre stegene ordrett
    før nettleseren åpner EODHD, «Lim inn nøkkelen her og trykk Enter:» rett
    under, nøkkelen som stjerner, og takke-setningen rett etter."""

    @staticmethod
    def _boksen(sti) -> tuple[list[str], list[str], int]:
        kode = _kode(sti)
        strek = [i for i, l in enumerate(kode) if l in ("Write-Host $strek -ForegroundColor Yellow", 'echo "$strek"')]
        assert len(strek) == 2, strek
        a, b = strek
        tekster = [
            re.fullmatch(r"""(?:Write-Host '(.*)' -ForegroundColor Yellow|echo "(.*)")""", l) for l in kode[a + 1 : b]
        ]
        assert all(tekster), kode[a + 1 : b]
        return [m.group(1) or m.group(2) for m in tekster], kode, b

    @pytest.mark.parametrize("sti", [PS1, SH])
    def test_boksen_staar_ordrett_mellom_to_streker(self, sti):
        """Ville feilet hvis ett ord i boksen var endret, et steg manglet, eller
        boksen ikke sto mellom to streker, på Windows eller Mac."""
        tekster, kode, _ = self._boksen(sti)
        assert " ".join(tekster) == BOKSEN[sti]
        assert len(tekster) == 4 and tekster[0].startswith("1. ") and tekster[2].startswith("3. ")
        # Svaret kl. 18:35: linja om pausen står sist, etter forklaringen.
        assert tekster[3] == PAUSELINJA
        strek = {PS1: "$strek = '=' * 72", SH: 'strek="' + "=" * 72 + '"'}[sti]
        assert kode.count(strek) == 1

    @pytest.mark.parametrize("sti", [PS1, SH])
    def test_dashbordet_aapnes_etter_boksen_og_spoersmaalet_staar_rett_under(self, sti):
        """Ville feilet hvis nettleseren åpnet EODHD før boksen, åpnet
        registreringssiden i stedet for dashbordet (EODHD sender derfra til
        innlogging, sjekket 14.12), eller spørsmålet ikke sto rett under."""
        _, kode, b = self._boksen(sti)
        # T2 (gruppens svar 14.12): spørsmålet står først i løkka, som spør
        # igjen når EODHD avviser nøkkelen.
        ventet = [AAPNE[sti], LOEKKA[sti], *SPOERSMAALET[sti]]
        assert kode[b + 1 : b + 1 + len(ventet)] == ventet
        assert "eodhd.com/register" not in "\n".join(kode)

    @pytest.mark.parametrize("sti", [PS1, SH])
    def test_pausen_er_15_sekunder_og_bare_med_nettleseren(self, sti):
        """Svaret kl. 18:35 (funnet i installasjonstesten 14.12): ville feilet
        hvis nettleseren åpnet eodhd.com med en gang, pausen ikke var 15
        sekunder, eller skriptet ventet også uten nettleser (testene og CI)."""
        kode = _kode(sti)
        tekst = "\n".join(kode)
        assert kode.count(PAUSEN[sti]) == 1
        assert "Nettleseren åpner nå eodhd.com." not in tekst
        if sti == SH:
            funksjonen = tekst[tekst.index("aapne_etter_pause() {") :].split("\n}\n", 1)[0]
            assert '[ "$UTEN_NETTLESER" != "1" ]' in funksjonen
            assert funksjonen.index('sleep "$PAUSE_FOER_EODHD"') < funksjonen.index('aapne "$1"')

    @pytest.mark.parametrize("sti", [PS1, SH])
    def test_de_gamle_linjene_er_borte(self, sti):
        """Ville feilet hvis linjene om nøkkelen fra svarene kl. 00:12 og 01:08,
        eller «Nøkkelen er lagret i .env.», sto igjen ved siden av boksen."""
        tekst = "\n".join(_kode(sti))
        for borte in (
            "Lim inn API-nøkkelen fra EODHD her",
            "Du finner nøkkelen under «API token»",
            "Har du ingen ennå",
            "Nøkkelen er lagret i .env.",
            "Read-Host 'Nøkkelen'",
            '"Nøkkelen: "',
        ):
            assert borte not in tekst, borte

    def test_windows_viser_stjerner(self):
        """Ville feilet hvis nøkkelen ble lest med ekko på Windows."""
        assert SPOERSMAALET[PS1][0].endswith("-AsSecureString")

    def test_mac_leser_noekkelen_med_stjerner(self):
        """Ville feilet hvis start.sh leste nøkkelen med ekko, eller uten en
        stjerne for hvert tegn."""
        kode = _kode(SH)
        funksjonen = kode[kode.index("les_noekkel() {") : kode.index("}", kode.index("les_noekkel() {")) + 1]
        assert "while IFS= read -r -s -n1 tegn; do" in funksjonen and "printf '*'" in funksjonen

    @pytest.mark.skipif(_bash() is None, reason="krever bash")
    def test_stjernene_tilbaketasten_og_kontrolltegnene_i_bash(self):
        """Ville feilet hvis vinduet på Mac viste nøkkelen, ikke ga én stjerne
        per tegn, ikke slettet med tilbaketasten, eller tok med kontrolltegnet
        fra Ctrl+V. Nøkkelen er falsk, og skrives ikke ut: bash sier bare om den
        ble riktig."""
        tekst = SH.read_text(encoding="utf-8")
        start = tekst.index("les_noekkel() {")
        funksjonen = tekst[start : tekst.index("\n}\n", start) + 3]
        skript = funksjonen + 'les_noekkel\n[ "$noekkel" = abde ] && echo RIKTIG\n'
        ut = subprocess.run(
            [_bash(), "-c", skript], input=b"abc\x7fd\x16e\n", capture_output=True, timeout=30, check=False
        )
        assert ut.stdout == b"***\b \b**\nRIKTIG\n", ut.stdout + ut.stderr

    @pytest.mark.skipif(_bash() is None, reason="krever bash")
    def test_bracketed_paste_tas_ikke_med_i_bash(self):
        """BL11 i gjennomgangen 14.12 (lav). Ville feilet hvis «[200~» og
        «[201~», som en terminal med «bracketed paste» legger rundt det som
        limes inn, kom med i nøkkelen eller fikk stjerner. Nøkkelen er falsk,
        og skrives ikke ut."""
        tekst = SH.read_text(encoding="utf-8")
        start = tekst.index("les_noekkel() {")
        funksjonen = tekst[start : tekst.index("\n}\n", start) + 3]
        skript = funksjonen + 'les_noekkel\n[ "$noekkel" = abcd ] && echo RIKTIG\n'
        ut = subprocess.run(
            [_bash(), "-c", skript],
            input=b"\x1b[200~ab\x7fbcd\x1b[201~\n",
            capture_output=True,
            timeout=30,
            check=False,
        )
        assert ut.stdout == b"**\b \b***\nRIKTIG\n", ut.stdout + ut.stderr

    @pytest.mark.parametrize("sti", [PS1, SH])
    def test_takk_setningen_rett_etter_at_noekkelen_er_lagret(self, sti):
        """Ville feilet hvis takke-setningen manglet, ikke sto rett etter at
        nøkkelen er lagret og før hentingen, nevnte Gemma på Mac, eller tiden
        ikke kom fra én konstant med plassholderen til tallet er målt."""
        kode = _kode(sti)
        linja = TAKK_LINJA[sti]
        assert kode.count(linja) == 1 and kode.count(TIDEN[sti]) == 1
        lagret = {PS1: "Remove-Variable noekkel, nye", SH: "unset noekkel"}[sti]
        assert kode[kode.index(lagret) + 1] == linja
        assert kode.index(linja) < kode.index(STEGENE[sti][2])
        assert ("Gemma" in TAKK[sti]) is (sti == PS1) and "Gemma" not in TAKK_UTEN_GEMMA
        variabel = {PS1: "$FoersteGangTid", SH: "$FOERSTE_GANG_TID"}[sti]
        assert sum(variabel in l for l in kode if l != TIDEN[sti]) == 1


class _Eodhd(BaseHTTPRequestHandler):
    """En falsk EODHD (TH1 i gjennomgangen 14.12). Nøkkelen velger svaret:
    «treg» svarer først etter 3 sekunder."""

    kall: list = []
    STATUS = {"falsk-riktig": 200, "falsk-feil": 401, "falsk-sperret": 403, "falsk-nede": 500, "falsk-kvote": 429}

    def do_GET(self):  # noqa: N802
        from urllib.parse import parse_qs, urlsplit

        deler = urlsplit(self.path)
        sporring = parse_qs(deler.query)
        type(self).kall.append((deler.path, sporring))
        noekkel = sporring.get("api_token", [""])[0]
        if noekkel == "falsk-treg":
            time.sleep(3)
        status = self.STATUS.get(noekkel, 200)
        data = json.dumps({"apiRequests": 1, "dailyRateLimit": 20, "extraLimit": 0}).encode()
        try:
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except OSError:
            return

    def log_message(self, *_):
        pass


@pytest.fixture
def eodhd(monkeypatch):
    """Den falske EODHD, med KVOTE_URL i fetch_prices pekt dit."""
    import fetch_prices as fp

    klasse = type("FalskEodhd", (_Eodhd,), {"kall": []})
    tjener, url = _tjener(klasse)
    monkeypatch.setattr(fp, "KVOTE_URL", f"{url}/api/user")
    monkeypatch.setattr(fp, "SJEKK_TIDSFRIST", 1)
    yield fp, klasse
    tjener.shutdown()
    tjener.server_close()


class TestNoekkelenSjekkes:
    """T2 (gruppens svar 14.12): nøkkelen sjekkes med /api/user før takken.
    Sjekken går gjennom hent_kvote i fetch_prices.py, den eneste funksjonen
    som kaller /api/user (AD-2), og nøkkelen går til den i miljøet, aldri på
    kommandolinja."""

    @pytest.mark.parametrize(
        ("noekkel", "kode"),
        [
            ("falsk-riktig", 0),
            ("falsk-feil", 5),
            ("falsk-sperret", 5),
            ("falsk-nede", 6),
            ("falsk-kvote", 6),
            ("falsk-treg", 6),
        ],
    )
    def test_svaret_fra_eodhd_gir_koden(self, eodhd, monkeypatch, capsys, noekkel, kode):
        """Ville feilet hvis en nøkkel EODHD avviser med 401 eller 403, ble
        godtatt, eller hvis en annen feil eller et tidsavbrudd avviste
        nøkkelen og låste brukeren ute, eller hvis sjekken ventet 30 sekunder
        i stedet for tidsfristen. Nøkkelen står aldri i utskriften."""
        fp, klasse = eodhd
        monkeypatch.setenv("EODHD_API_KEY", noekkel)
        with pytest.raises(SystemExit) as slutt:
            fp.main(["--sjekk-noekkel"])
        assert slutt.value.code == kode
        assert [sti for sti, _ in klasse.kall] == ["/api/user"]
        assert klasse.kall[0][1] == {"api_token": [noekkel], "fmt": ["json"]}
        ut = capsys.readouterr()
        assert "falsk-" not in ut.out + ut.err and ut.out.strip(), ut

    def test_uten_nett_lagres_noekkelen(self, eodhd, monkeypatch, capsys):
        """Ville feilet hvis vinduet avviste nøkkelen når EODHD ikke kan
        nås, eller skrev adressen med nøkkelen fra feilen."""
        fp, _ = eodhd

        def get(url, params, timeout):
            raise fp.requests.ConnectionError(f"{url}?api_token={params['api_token']}")

        monkeypatch.setattr(fp.requests, "get", get)
        monkeypatch.setenv("EODHD_API_KEY", "falsk-uten-nett")
        with pytest.raises(SystemExit) as slutt:
            fp.main(["--sjekk-noekkel"])
        assert slutt.value.code == 6
        ut = capsys.readouterr()
        assert "falsk-" not in ut.out + ut.err and "ConnectionError" in ut.out

    def test_uten_noekkel_ingen_kall(self, eodhd, monkeypatch):
        """Ville feilet hvis sjekken kalte EODHD uten en nøkkel i miljøet,
        eller leste nøkkelen fra .env."""
        fp, klasse = eodhd
        monkeypatch.delenv("EODHD_API_KEY", raising=False)
        with pytest.raises(SystemExit) as slutt:
            fp.main(["--sjekk-noekkel"])
        assert slutt.value.code == 6 and klasse.kall == []

    @pytest.mark.parametrize("sti", [PS1, SH])
    def test_loekka_sjekker_foer_noekkelen_lagres(self, sti):
        """Ville feilet hvis nøkkelen ble lagret før sjekken, eller etter et
        nei fra EODHD, hvis vinduet ikke spurte igjen med gruppens linje, eller
        hvis den ikke lagret og sa fra kort når sjekken ikke kunne gjøres."""
        kode = _kode(sti)
        loekka = kode.index(LOEKKA[sti])
        sporsmaal = kode.index(SPOERSMAALET[sti][0])
        sjekken = kode.index(SJEKKEN[sti][0])
        assert loekka < sporsmaal < sjekken
        assert kode[sjekken : sjekken + len(SJEKKEN[sti])] == SJEKKEN[sti]
        etter = sjekken + len(SJEKKEN[sti])
        assert kode[etter : etter + len(ETTER_LOEKKA[sti])] == ETTER_LOEKKA[sti]
        lagres = {
            PS1: '[IO.File]::WriteAllText((Join-Path (Get-Location) \'.env\'), (($nye -join "`r`n") + "`r`n"), (New-Object System.Text.UTF8Encoding($false)))',
            SH: "mv .env.ny .env",
        }[sti]
        assert kode.count(lagres) == 1 and kode.index(lagres) > etter
        assert sum(AVVIST in l for l in kode) == 1 and sum(USJEKKET in l for l in kode) == 1

    @WINDOWS
    @pytest.mark.parametrize(("noekkel", "kode"), [("falsk-riktig", 0), ("falsk-feil", 5), ("falsk-nede", 6)])
    def test_sjekk_noekkel_i_powershell(self, tmp_path, noekkel, kode):
        """Ville feilet hvis Sjekk-Noekkel skrev noe i vinduet, ga nøkkelen
        på kommandolinja eller i loggfila, ikke ga koden fra sjekken, eller
        lot EODHD_API_KEY stå igjen i miljøet etterpå."""
        from test_dobbeltklikk import _funksjonen_i_start_ps1

        falsk = tmp_path / "falsk"
        falsk.mkdir()
        (falsk / "uv.cmd").write_text(
            "@echo sjekk %*\r\n"
            '@if "%EODHD_API_KEY%"=="falsk-riktig" exit /b 0\r\n'
            '@if "%EODHD_API_KEY%"=="falsk-feil" exit /b 5\r\n'
            "@exit /b 6\r\n",
            encoding="utf-8",
        )
        logg = tmp_path / "data" / "start.log"
        navn = ("Ny-Datamappe", "Les-Delt", "Kjoer-Steg", "Sjekk-Noekkel")
        funksjonene = "\n".join(_funksjonen_i_start_ps1(n) for n in navn)
        skript = (
            "[Console]::OutputEncoding = [Text.Encoding]::UTF8\n$ErrorActionPreference = 'Stop'\n"
            f"$Logg = '{logg}'\n{funksjonene}\n$env:EODHD_API_KEY = 'fra-foer'\n"
            f"$k = Sjekk-Noekkel '{noekkel}'\nWrite-Host \"KODE $k ETTER $env:EODHD_API_KEY\""
        )
        ut = _ps(skript, {"PATH": f"{falsk}{os.pathsep}{os.environ['PATH']}"})
        assert ut.stdout.splitlines() == [f"KODE {kode} ETTER fra-foer"], ut.stdout + ut.stderr
        innhold = logg.read_text(encoding="utf-8")
        assert "sjekk run python src/sjekk_noekkel.py" in innhold and "falsk-" not in innhold

    @pytest.mark.skipif(_bash() is None, reason="krever bash")
    @pytest.mark.parametrize(("noekkel", "kode"), [("falsk-riktig", 0), ("falsk-feil", 5), ("falsk-nede", 6)])
    def test_sjekk_noekkel_i_bash(self, tmp_path, noekkel, kode):
        """Som over, for vinduet på Mac."""
        tekst = SH.read_text(encoding="utf-8")
        start = tekst.index("sjekk_noekkel() {")
        funksjonen = tekst[start : tekst.index("\n}\n", start) + 3]
        logg = tmp_path / "data" / "start.log"
        skript = (
            f'LOGG="{logg.as_posix()}"\n'
            'uv() { echo "sjekk $*"; case "${EODHD_API_KEY:-}" in falsk-riktig) return 0 ;; '
            "falsk-feil) return 5 ;; *) return 6 ;; esac; }\n"
            f'{funksjonen}sjekk_noekkel "{noekkel}"\necho "KODE $? ETTER ${{EODHD_API_KEY:-tom}}"\n'
        )
        ut = subprocess.run([_bash(), "-c", skript], capture_output=True, timeout=30, check=False)
        assert ut.stdout.decode("utf-8").splitlines() == [f"KODE {kode} ETTER tom"], ut
        innhold = logg.read_text(encoding="utf-8")
        assert "sjekk run python src/sjekk_noekkel.py" in innhold and "falsk-" not in innhold

    def test_sjekk_noekkel_py_er_bare_en_inngang_til_fetch_prices(self, eodhd, monkeypatch, capsys):
        """CI 14.12 (dobbeltklikk på Windows): skriptene kaller sjekken som
        en egen fil, så kommandoen for hentingen står én gang. Ville feilet
        hvis sjekk_noekkel.py hadde sin egen henting (AD-2), ikke ga koden
        fra --sjekk-noekkel, eller tok noe fra kommandolinja."""
        import runpy

        tekst = (ROT / "src" / "sjekk_noekkel.py").read_text(encoding="utf-8")
        assert "requests" not in tekst and 'fetch_prices.main(["--sjekk-noekkel"])' in tekst
        for skript in (PS1, SH):
            kode = "\n".join(_kode(skript))
            assert kode.count("uv run python src/sjekk_noekkel.py") == 1
            assert "--sjekk-noekkel" not in kode
        monkeypatch.setattr(sys, "argv", ["sjekk_noekkel.py", "--les-boerslista"])
        monkeypatch.setenv("EODHD_API_KEY", "falsk-feil")
        with pytest.raises(SystemExit) as utgang:
            runpy.run_path(str(ROT / "src" / "sjekk_noekkel.py"), run_name="__main__")
        _, klasse = eodhd
        assert utgang.value.code == 5
        assert klasse.kall == [("/api/user", {"api_token": ["falsk-feil"], "fmt": ["json"]})]
        assert "falsk-" not in capsys.readouterr().out

    def test_dokumentene_sier_at_noekkelen_sjekkes(self):
        """Regel 19. Ville feilet hvis installasjonen eller hjelpen ikke sa at
        nøkkelen sjekkes med /api/user før den lagres, og hva vinduet sier
        når EODHD avviser den."""
        for tekst in (installasjonen(), HJELP.read_text(encoding="utf-8")):
            assert f"«{AVVIST}»" in tekst and "`/api/user`" in tekst


# Gruppens svar 14.12 kl. 01:47, ordrett der det er gruppens ord: korte
# linjer med vanlige ord i vinduet, og det tekniske i loggfila.
HENTER = "Henter kursene, regner signalet og lager KI-tekst"
KURSENE = "Kursene ble ikke hentet. Appen åpnes likevel, med det som er hentet før. Loggfila: "
# Det tekniske hentingen skriver: kall, kvoter, AD-7, story-numre, børsdager og filnavn.
TEKNISK = "16 kall brukt av 20 i dag (AD-7), story 2.3, 250 boersdager, fila data/kurser.csv"
STEGENE = {
    PS1: [
        "$kode = Kjoer-Steg 'Installerer appen' 'uv sync'",
        "$kode = Kjoer-Steg 'Lager demodataene' 'uv run python src/demo.py'",
        f"$kode = Kjoer-Steg '{HENTER}' 'uv run python src/fetch_prices.py'",
    ],
    SH: [
        'kjoer_steg "Installerer appen" uv sync',
        'kjoer_steg "Lager demodataene" uv run python src/demo.py || stopp "Demodataene kunne ikke lages. Lukk '
        'andre vinduer der demoen kjører, og dobbeltklikk på nytt. Loggfila: $LOGG"',
        f'kjoer_steg "{HENTER}" uv run python src/fetch_prices.py',
    ],
}


def _kodene_i_start_sh() -> str:
    """Kodene fra hentingen, slik de står i start.sh."""
    return "\n".join(re.findall(r"^KODE_\w+=\d+$", SH.read_text(encoding="utf-8"), re.M))


def test_kodene_i_start_sh_er_de_samme_som_i_hentingen():
    """Story 8.57 (ECH1 i gjennomgangen): ville feilet hvis en av kodene i
    start.sh var en annen enn i fetch_prices.py."""
    import fetch_prices as fp

    assert _kodene_i_start_sh().splitlines() == [
        f"KODE_BARE_INDEKSEN={fp.KODE_BARE_INDEKSEN}",
        f"KODE_BARE_TATT_INN={fp.KODE_BARE_TATT_INN}",
    ]


class TestKorteLinjer:
    """Svaret 14.12 kl. 01:47: vinduet viser korte linjer med vanlige ord, og
    det tekniske fra uv sync, demoen, hentingen og webserveren går til
    loggfila. Feiler noe, sier vinduet det med én linje og stien til
    loggfila."""

    @pytest.mark.parametrize("sti", [PS1, SH])
    def test_stegene_gaar_gjennom_loggfila(self, sti):
        """Ville feilet hvis uv sync, demoen eller hentingen skrev rett i
        vinduet i stedet for til loggfila."""
        kode = _kode(sti)
        for steg in STEGENE[sti]:
            assert kode.count(steg) == 1, steg
        for linje in kode:
            assert not re.fullmatch(r"uv (sync|run python src/(demo|fetch_prices)\.py)( \|\|.*)?", linje), linje
        loggen = {
            PS1: "$Logg = Join-Path (Get-Location).ProviderPath 'data\\start.log'",
            SH: 'LOGG="$PWD/data/start.log"',
        }
        assert kode.count(loggen[sti]) == 1

    @pytest.mark.parametrize("sti", [PS1, SH])
    def test_de_tekniske_linjene_er_borte_fra_vinduet(self, sti):
        """Ville feilet hvis vinduet fortsatt sa «uv sync», antall kall,
        «Grunnen står i linjene over» eller filnavn som .env, eller «Starter
        appen.» i stedet for «Åpner OSE Signal …»."""
        meldinger = "\n".join(_meldingene(sti))
        for borte in (
            "Installerer pakkene (uv sync)",
            "uv sync gikk ut",
            "uv sync feilet",
            "Henter kurser. Er alt hentet, brukes ingen kall.",
            "Hentingen gikk ut med kode",
            "Grunnen står i linjene over",
            "EODHD_API_KEY= i .env",
            "Lager demobasen.",
            "demobasen kunne ikke lages",
            "Starter appen.",
            ".venv",
        ):
            assert borte not in meldinger, borte
        assert "Åpner OSE Signal …" in meldinger

    @pytest.mark.parametrize("sti", [PS1, SH])
    def test_en_feil_gir_en_linje_med_loggfila(self, sti):
        """Ville feilet hvis en feil i installasjonen, demoen, hentingen eller
        webserveren ikke sa hvor loggfila ligger."""
        meldinger = _meldingene(sti)
        logg, web = {PS1: ("$Logg", "$LoggWeb"), SH: ("$LOGG", "$LOGG_WEB")}[sti]
        for start, fil in (
            ("Installasjonen av appen feilet. Sjekk at maskinen er koblet til nettet", logg),
            ("Installasjonen av appen feilet, fordi den andre versjonen av OSE Signal kjører fra denne mappa.", logg),
            ("Demodataene kunne ikke lages.", logg),
            (KURSENE, logg),
            ("appen svarte ikke etter 2 minutter. Lukk vinduet og dobbeltklikk på nytt. Loggfila: ", web),
        ):
            treff = [m for m in meldinger if start in m]
            assert len(treff) == 1, (start, treff)
            assert f"Loggfila: {fil}" in treff[0], treff[0]
        stoppet = [m for m in meldinger if "appen stoppet med kode" in m]
        assert len(stoppet) == 1 and "Ellers står grunnen i loggfila" in stoppet[0] and web in stoppet[0]
        # Rettet 27.12 (svar 4b, gruppens svar kl. 20:53): linja for PS1 var
        #     PS1: f'if ($kode -ne 0) {{ Write-Host "{KURSENE}$Logg" }}',
        # Nå kommer kode 7, en annen henting kjører, først, med sin egen beskjed.
        # Rettet 28.12 (story 8.57, C3, gruppens svar kl. 12:22): var «-ne 0». Ved
        # kode 3 og 4 er kursene hentet.
        hentingen = {
            PS1: f'elseif ($kode -notin 0, $KodeBareIndeksen, $KodeBareTattInn) {{ Write-Host "{KURSENE}$Logg" }}',
            # Rettet 28.12 (ECH1 i gjennomgangen av 8.57): var bare «= 0».
            SH: '[ "$kode" = 0 ] || [ "$kode" = "$KODE_BARE_INDEKSEN" ] || [ "$kode" = "$KODE_BARE_TATT_INN" ] || '
            f'echo "{KURSENE}$LOGG"',
        }
        assert hentingen[sti] in _kode(sti)

    @pytest.mark.parametrize("sti", [PS1, SH])
    def test_webserveren_skriver_til_sin_loggfil(self, sti):
        """Ville feilet hvis waitress skrev i vinduet."""
        kode = "\n".join(_kode(sti))
        linja = {
            PS1: "'--listen=127.0.0.1:8000', '--threads=8', 'app:app' -NoNewWindow -PassThru -RedirectStandardError $LoggWeb",
            SH: 'PYTHONPATH=src uv run waitress-serve --listen=127.0.0.1:8000 --threads=8 app:app 2>"$LOGG_WEB" &',
        }[sti]
        assert kode.count(linja) == 1

    @WINDOWS
    # Rettet 28.12 (story 8.57, C3): var kode 3, som nå er «ferdig, men hovedindeksen mangler».
    @pytest.mark.parametrize("ut_kode", [0, 1])
    def test_steget_paa_windows_viser_en_kort_linje(self, tmp_path, ut_kode):
        """Ville feilet hvis utskriften fra hentingen, med antall kall og AD-7,
        kom i vinduet i stedet for i loggfila, eller vinduet ikke sa «ferdig»
        og «feilet», eller koden ble borte."""
        from test_dobbeltklikk import _funksjonen_i_start_ps1

        falsk = tmp_path / "falsk"
        falsk.mkdir()
        (falsk / "uv.cmd").write_text(
            f"@echo {TEKNISK}\r\n@echo feil fra python 1>&2\r\n@exit /b {ut_kode}\r\n", encoding="utf-8"
        )
        logg = tmp_path / "data" / "start.log"
        funksjonene = "\n".join(_funksjonen_i_start_ps1(n) for n in ("Ny-Datamappe", "Les-Delt", "Kjoer-Steg"))
        skript = (
            "[Console]::OutputEncoding = [Text.Encoding]::UTF8\n$ErrorActionPreference = 'Stop'\n"
            f"$Logg = '{logg}'\n{funksjonene}\n"
            f"$k = Kjoer-Steg '{HENTER}' 'uv run python src/fetch_prices.py'\nWrite-Host \"KODE $k\""
        )
        ut = _ps(skript, {"PATH": f"{falsk}{os.pathsep}{os.environ['PATH']}"})
        ventet = "ferdig" if ut_kode == 0 else "feilet"
        assert ut.stdout.splitlines() == [f"{HENTER} … {ventet}", f"KODE {ut_kode}"], ut.stdout + ut.stderr
        innhold = logg.read_text(encoding="utf-8")
        assert TEKNISK in innhold and "feil fra python" in innhold
        assert f"{HENTER}: uv run python src/fetch_prices.py (kode {ut_kode}) ===" in innhold

    @pytest.mark.skipif(_bash() is None, reason="krever bash")
    # Rettet 28.12 (story 8.57, ECH1 i gjennomgangen, gruppens svar kl. 16:01): var
    # bare kode 0 og 3, og kode 3 ga «feilet».
    @pytest.mark.parametrize(
        ("ut_kode", "ventet"),
        [(0, "ferdig"), (1, "feilet"), (3, "ferdig, men hovedindeksen mangler"), (4, "ferdig")],
    )
    def test_steget_i_bash_viser_en_kort_linje(self, tmp_path, ut_kode, ventet):
        """Som over, for vinduet på Mac."""
        tekst = SH.read_text(encoding="utf-8")
        start = tekst.index("kjoer_steg() {")
        funksjonen = tekst[start : tekst.index("\n}\n", start) + 3]
        logg = tmp_path / "data" / "start.log"
        skript = (
            f'LOGG="{logg.as_posix()}"\n' + _kodene_i_start_sh() + "\n"
            f'uv() {{ echo "{TEKNISK}"; echo "feil fra python" >&2; return {ut_kode}; }}\n'
            f'{funksjonen}kjoer_steg "{HENTER}" uv run python src/fetch_prices.py\necho "KODE $?"\n'
        )
        ut = subprocess.run([_bash(), "-c", skript], capture_output=True, timeout=30, check=False)
        assert ut.stdout.decode("utf-8").splitlines() == [f"{HENTER} … {ventet}", f"KODE {ut_kode}"], ut
        innhold = logg.read_text(encoding="utf-8")
        assert TEKNISK in innhold and "feil fra python" in innhold
        assert f"{HENTER}: uv run python src/fetch_prices.py ===" in innhold

    def test_dokumentene_sier_hvor_loggfila_ligger(self):
        """Regel 19. Ville feilet hvis installasjonen eller hjelpen ikke sa
        at vinduet viser korte linjer, og hvor loggfila ligger."""
        linja = "Vinduet viser bare korte linjer, som «Installerer appen … ferdig» og «Åpner OSE Signal …». Det tekniske står i loggfila `data\\start.log` i mappa (`data/start.log` på Mac), og det webserveren skriver, i `data\\webserver.log`. Feiler noe, sier vinduet det med én linje og hvor loggfila ligger."
        assert linja in installasjonen()
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert f"### Vinduet sier at noe feilet, og viser en loggfil.\n\n{linja}" in hjelp


class TestKIKoden:
    """AK3, AK4, AK7 og AK9 i koden."""

    def test_ingen_winget_og_intet_installasjonsprogram(self):
        """Ville feilet hvis Ollama ble installert med winget eller
        OllamaSetup.exe, som åpner Ollama-appen i et eget vindu og legger den i
        Oppstart, eller hvis noe startet Ollama-appen."""
        for sti in (PS1, KI, SNARVEI):
            tekst = "\n".join(_kode(sti)).lower()
            assert "winget" not in tekst and "ollamasetup" not in tekst and "ollama app" not in tekst, sti
        tekst = "\n".join(_kode(KI))
        # ECH11b i gjennomgangen 14.12 (lav): en fast versjon, den som
        # plassgrensen er regnet for (spesifikasjonen, «Kildekoden»), ikke den
        # siste, som ikke er prøvd.
        assert (
            "$KiZipUrl = 'https://github.com/ollama/ollama/releases/download/v0.40.22/ollama-windows-{0}.zip'" in tekst
        )
        assert "releases/latest" not in tekst
        assert "Join-Path $env:LOCALAPPDATA 'OSE Signal'" in tekst

    def test_proxyen_faar_paaloggingen_fra_windows(self):
        """ECH11a i gjennomgangen 14.12 (lav). Ville feilet hvis Ki-Last ikke
        sendte Windows-påloggingen til en proxy som krever den, som gir 407,
        eller satte den på en proxy som ikke finnes."""
        tekst = "\n".join(_kode(KI))
        last = tekst[tekst.index("function Ki-Last(") : tekst.index("function Ki-HentOllama(")]
        linja = "if ($foresp.Proxy) { $foresp.Proxy.Credentials = [Net.CredentialCache]::DefaultNetworkCredentials }"
        assert last.count(linja) == 1
        assert last.index("$foresp = [Net.HttpWebRequest]::Create($Url)") < last.index(linja)
        assert last.index(linja) < last.index("$svar = $foresp.GetResponse()")

    def test_serve_startes_uten_vindu(self):
        """AK7. Ville feilet hvis ollama serve ble startet gjennom
        Start-Process, som kan vise et vindu, og ikke med CreateNoWindow uten
        skallet."""
        tekst = "\n".join(_kode(KI))
        assert "Start-Process" not in tekst and "WindowStyle" not in tekst
        assert "$start.UseShellExecute = $false" in tekst and "$start.CreateNoWindow = $true" in tekst
        assert tekst.count("Ki-StartUtenVindu $Ollama 'serve'") == 1

    def test_grensen_er_20_minutter_uten_frist_paa_30_sekunder(self):
        """AK4. Ville feilet hvis Ollama fortsatt fikk 10, 30 eller 120
        sekunder, eller grensen ikke var 20 minutter."""
        tekst = "\n".join(_kode(KI))
        assert "Ki-Vent" not in tekst and "OSE_START_OLLAMA_VENT" not in tekst
        assert "return 1200" in tekst and "OSE_START_KI_GRENSE" in tekst

    def test_framdriften_har_hardt_mellomrom(self):
        """AK5, regel 21. Ville feilet med vanlig mellomrom foran %."""
        tekst = KI.read_text(encoding="utf-8-sig")
        assert "$Hardt = [char]0x00A0" in tekst
        # T5 (gruppens svar 14.12): prosent og MB i samme linje.
        assert 'Write-Host "Henter $Navn … $Prosent$Hardt% ($(Ki-MB $Hentet) av $(Ki-MB $Totalt) MB)"' in tekst

    def test_linja_om_tillatelsen_vises_ikke(self):
        """Ollamas dokumentasjon: installasjonen trenger ikke
        administratorrettigheter. Ville feilet hvis linja om Windows'
        spørsmål om tillatelse sto i et skript, eller noe ba om
        administratorrettigheter (UAC omgås eller besvares aldri)."""
        for sti in (PS1, KI, SNARVEI, SH):
            tekst = sti.read_text(encoding="utf-8-sig")
            assert TILLATELSEN not in tekst and "RunAs" not in tekst and "-Verb" not in tekst, sti

    def test_bare_den_ekte_versjonen_paa_windows_henter_gemma(self):
        """AK9 og svaret kl. 00:28. Ville feilet hvis demoen kunne hente Gemma
        eller starte Ollama, hvis KI-installasjonen kom etter hentingen eller
        før nøkkelen, eller hvis start.sh hentet Gemma på Mac."""
        tekst = PS1.read_text(encoding="utf-8-sig")
        # Svaret 14.12 kl. 02:05: Ki-Forbered før boksen, Ki-Installer der
        # Tilby-KI sto.
        kall = "Ki-Installer $ki"
        forbered = "$ki = Ki-Forbered (Split-Path -Parent $PSScriptRoot)"
        assert tekst.count(kall) == 1 and tekst.count(forbered) == 1 and tekst.count("ki-modell.ps1") == 1
        assert "Tilby-KI" not in tekst
        demo_gren = tekst.index("Kjoer-Steg 'Lager demodataene'")
        ekte_gren = tekst.index("Remove-Item Env:OSE_DEMO")
        boksen = tekst.index("Write-Host '1. Lag en gratis konto, eller logg inn.'")
        assert demo_gren < ekte_gren < tekst.index("ki-modell.ps1") < tekst.index(forbered) < boksen
        assert boksen < tekst.index(TAKK_LINJA[PS1]) < tekst.index(kall)
        assert tekst.index(kall) < tekst.index("uv run python src/fetch_prices.py")
        for fil in START.iterdir():
            if fil.name not in ("start.ps1", "ki-modell.ps1"):
                assert "Tilby-KI" not in fil.read_text(encoding="utf-8-sig"), fil
        for fil in (f for f in ROT.glob("Start*") if f.is_file()):
            assert "ki-modell" not in fil.read_text(encoding="utf-8", errors="replace"), fil
        mac = "\n".join(_kode(SH)).lower()
        assert "ollama" not in mac and "gemma" not in mac and "ki-modell" not in mac
        assert KI.read_bytes().startswith(b"\xef\xbb\xbf")


class TestAdressen:
    """AK11: nettleseren åpnes på ose-signal.localhost, og ingen linje viser
    127.0.0.1 på Windows."""

    def test_windows_aapner_vertsnavnet_og_spoer_127_0_0_1(self):
        """Ville feilet hvis nettleseren ble åpnet på 127.0.0.1, eller hvis
        skriptet spurte appen på vertsnavnet, som bare nettleseren kjenner."""
        tekst = "\n".join(_kode(PS1))
        assert f"$Adresse = '{ADRESSEN}'" in tekst and "$Lokal = 'http://127.0.0.1:8000'" in tekst
        assert "if (Svarer $Lokal) { $klar = $true; break }" in tekst and "Svarer $Adresse" not in tekst

    @pytest.mark.parametrize("sti", [PS1, KI, SNARVEI])
    def test_ingen_linje_viser_adressen_eller_porten_paa_windows(self, sti):
        """Svaret 14.12 kl. 01:08. Ville feilet hvis en linje i vinduet på
        Windows viste 127.0.0.1, localhost eller porten, for eksempel «Appen
        kjører på http://127.0.0.1:8000.» eller «Den andre versjonen av OSE
        Signal kjører allerede på http://ose-signal.localhost:8000». Bare
        lenken har adressen, inne i OSC 8, der den ikke vises. Svaret
        kl. 01:22 gir ett navngitt unntak: linja GAMLE_VINDUET i snarvei.ps1,
        for det gamle konsollvinduet. Testen er ellers like streng."""
        unntak = 0
        for linje in _meldingene(sti):
            if sti == SNARVEI and linje == f"Write-Host '{GAMLE_VINDUET}'":
                unntak += 1
                continue
            synlig = linje.replace("$e]8;;$Adresse$e\\", "")
            assert "127.0.0.1" not in synlig and "localhost" not in synlig, linje
            # T1 (gruppens svar 14.12): heller ikke den egne porten til Ollama.
            assert not re.search(r"(?<![\d.])8000\b|11434|11435", synlig), linje
            assert not re.search(r"\$(Adresse|Lokal|KiUrl|KiStandardUrl|Url)\b", synlig), linje
        assert unntak == (1 if sti == SNARVEI else 0)

    def test_webserveren_faar_bare_vise_advarsler_og_feil(self):
        """Svaret 14.12 kl. 01:08 (spørsmål 10). Ville feilet hvis start.ps1
        ikke ba webserveren holde «Serving on http://127.0.0.1:8000» for seg
        selv før den startes."""
        tekst = "\n".join(_kode(PS1))
        linja = "$env:OSE_WAITRESS_BARE_FEIL = '1'"
        assert tekst.count(linja) == 1
        assert tekst.index(linja) < tekst.index("'run', 'waitress-serve'")
        # Mac endres ikke (svaret kl. 01:08), og der står linja som før.
        assert "OSE_WAITRESS_BARE_FEIL" not in "\n".join(_kode(SH))

    def test_serving_on_vises_ikke_med_variabelen(self, monkeypatch, caplog):
        """Svaret 14.12 kl. 01:08. waitress-serve setter loggeren «waitress»
        til INFO før den importerer app:app, og skriver så «Serving on …».
        Ville feilet hvis app.py ikke satte loggeren til advarsler og feil
        med OSE_WAITRESS_BARE_FEIL=1, eller gjorde det uten (Docker skriver
        linja, og README-en og hjelpen viser den)."""
        from waitress.server import create_server

        logger = logging.getLogger("waitress")
        foer = logger.level
        tjener = create_server(app_modul.app, host="127.0.0.1", port=0)
        try:
            caplog.set_level(logging.NOTSET)
            for verdi, ventet in ((None, True), ("1", False)):
                logger.setLevel(logging.INFO)
                if verdi is None:
                    monkeypatch.delenv("OSE_WAITRESS_BARE_FEIL", raising=False)
                else:
                    monkeypatch.setenv("OSE_WAITRESS_BARE_FEIL", verdi)
                app_modul.waitress_bare_feil()
                caplog.clear()
                tjener.print_listen("Serving on http://{}:{}")
                vist = [r.getMessage() for r in caplog.records if "Serving on" in r.getMessage()]
                assert bool(vist) is ventet, (verdi, vist)
            # Feil fra webserveren vises fortsatt.
            caplog.clear()
            tjener.log_info("falsk feil", "error")
            assert [r.getMessage() for r in caplog.records] == ["falsk feil"]
        finally:
            tjener.close()
            logger.setLevel(foer)

    @pytest.mark.parametrize("sti", [PS1, SH])
    def test_appen_starter_og_kjoerer_uten_adressen(self, sti):
        """Ville feilet hvis linjene om appen fortsatt hadde adressen."""
        meldinger = "\n".join(_meldingene(sti))
        # Svaret 14.12 kl. 01:47: «Åpner OSE Signal …» i stedet for «Starter appen.».
        assert "Åpner OSE Signal …" in meldinger
        assert "Starter appen på" not in meldinger
        assert "appen svarte ikke etter 2 minutter." in meldinger
        # T7 (gruppens svar 14.12, «Linja tilbake på Mac»): Mac viser adressen
        # som før 8.47, fordi Terminal kanskje ikke kan trykke på lenken, og
        # http://127.0.0.1:8000 virker alltid der. Windows viser den ikke.
        if sti == PS1:
            assert "Appen kjører." in meldinger and "Appen kjører på" not in meldinger
        else:
            kode = _kode(SH)
            assert kode.count('echo "Appen kjører på $ADRESSE."') == 1 and 'echo "Appen kjører."' not in kode
            assert kode.index('echo "Appen kjører på $ADRESSE."') < kode.index('aapne "$ADRESSE"')
            assert 'ADRESSE="http://127.0.0.1:8000"' in kode


class TestLenken:
    """AK14: lenken «Trykk her for å åpne OSE Signal» etter nettleseren."""

    def test_start_ps1_gir_adressen_til_lenken_etter_nettleseren(self):
        """Ville feilet hvis lenken ikke fikk adressen, eller rekkefølgen med
        appen som svarer, snarveien og nettleseren var en annen."""
        tekst = PS1.read_text(encoding="utf-8-sig")
        kall = (
            "Snarvei-Og-Nettleser $Versjon (Split-Path -Parent $PSScriptRoot) "
            "{ -not $server.HasExited } { Start-Process $Adresse } $Adresse"
        )
        assert tekst.count(kall) == 1
        assert "Start-Process $Adresse" not in tekst.replace(kall, "")
        assert tekst.index(". (Join-Path $PSScriptRoot 'snarvei.ps1')") < tekst.index(kall)
        assert tekst.index("Write-Host 'Appen kjører.'") < tekst.index(kall) < tekst.index("$server.WaitForExit()")

    def test_start_sh_skriver_lenken_med_osc_8_etter_nettleseren(self):
        """Ville feilet hvis Mac ikke fikk lenken, med adressen bare inne i
        lenken, eller fikk den før nettleseren."""
        tekst = "\n".join(_kode(SH))
        linja = 'printf \'\\033]8;;%s\\033\\\\%s\\033]8;;\\033\\\\\\n\' "$ADRESSE" "Trykk her for å åpne OSE Signal"'
        assert tekst.count(linja) == 1, linja
        assert tekst.index('aapne "$ADRESSE"') < tekst.index(linja) < tekst.index('wait "$server"')

    def test_snarvei_ps1_har_lenken_og_linja_for_det_gamle_vinduet(self):
        """Spørsmål 6 og svarene 14.12 kl. 01:08 og 01:22. Ville feilet hvis
        lenken ikke var en OSC 8-lenke, bare i Windows Terminal, eller det
        gamle vinduet fikk noe annet enn gruppens linje."""
        tekst = SNARVEI.read_text(encoding="utf-8-sig")
        assert 'Write-Host "$e]8;;$Adresse$e\\Trykk her for å åpne OSE Signal$e]8;;$e\\"' in tekst
        assert f"Write-Host '{GAMLE_VINDUET}'" in tekst
        assert sum(LENKEN in l for l in _kode(SNARVEI)) == 1
        assert "Åpnet ikke nettleseren seg" not in tekst and "adressefeltet" not in tekst
        assert "if (-not $env:WT_SESSION) { return $false }" in tekst


def _snarvei(tmp_path, versjon="ekte", foer="", kjoerer="{ $true }", **miljoe):
    rot, skrivebord = _rot(tmp_path)
    skript = (
        "$ErrorActionPreference = 'Stop'; [Console]::OutputEncoding = [Text.Encoding]::UTF8; $script:n = 0; "
        f". '{SNARVEI}'; {foer} "
        f"Snarvei-Og-Nettleser {versjon} '{rot}' {kjoerer} {{ Write-Host 'FALSK NETTLESER ÅPNET' }} '{ADRESSEN}'; "
        "Write-Host 'videre'"
    )
    standard = {
        "OSE_SKRIVEBORD": str(skrivebord),
        "OSE_START_SVAR_JA": "",
        "OSE_START_UTEN_NETTLESER": "",
        "WT_SESSION": None,
    }
    return _ps(skript, {**standard, **miljoe}), rot, skrivebord


@WINDOWS
class TestSnarveienOgLenken:
    """AK8 og AK14 med PowerShell: snarveien uten spørsmål, så nettleseren,
    så lenken."""

    @pytest.mark.parametrize(("versjon", "navn"), [("ekte", "OSE Signal"), ("demo", "OSE Signal (demo)")])
    def test_snarveien_lages_uten_spoersmaal_foer_nettleseren(self, tmp_path, versjon, navn):
        """Ville feilet hvis vinduet spurte eller ventet, eller snarveien ikke
        ble laget før nettleseren ble åpnet."""
        start = time.monotonic()
        ut, _, skrivebord = _snarvei(tmp_path, versjon)
        assert time.monotonic() - start < 30
        tekst = ut.stdout
        assert ut.returncode == 0, tekst + ut.stderr
        assert "Lage snarveien" not in tekst and "Skriv j" not in tekst and "når du har svart" not in tekst, tekst
        assert tekst.index(f"Snarveien «{navn}» ligger på skrivebordet.") < tekst.index("FALSK NETTLESER ÅPNET")
        assert (skrivebord / f"{navn}.lnk").exists()

    def test_lenken_i_windows_terminal(self, tmp_path):
        """Ville feilet hvis lenken ikke var en OSC 8-lenke med adressen bare
        inne i lenken, eller kom før nettleseren."""
        ut, _, _ = _snarvei(tmp_path, foer="function Kan-Lenke { $true };")
        lenken = f"\x1b]8;;{ADRESSEN}\x1b\\{LENKEN}\x1b]8;;\x1b\\"
        tekst = ut.stdout
        assert tekst.count(lenken) == 1, repr(tekst) + ut.stderr
        assert tekst.index("FALSK NETTLESER ÅPNET") < tekst.index(lenken) < tekst.index("videre")
        assert tekst.count(LENKEN) == 1
        # Svaret 14.12 kl. 01:22: det nye vinduet viser bare den klikkbare lenken.
        assert GAMLE_VINDUET not in tekst and "adresselinja" not in tekst

    def test_det_gamle_vinduet_faar_gruppens_linje(self, tmp_path):
        """Spørsmål 6 og svarene 14.12 kl. 01:08 og 01:22. Ville feilet hvis
        det gamle konsollvinduet fikk escape-tegn den ikke kan vise, en
        lenketekst som ikke kan trykkes på, eller adressen i en annen linje
        enn gruppens."""
        ut, _, _ = _snarvei(tmp_path)
        linjene = [l.strip() for l in ut.stdout.splitlines() if l.strip()]
        assert linjene[-3:] == ["FALSK NETTLESER ÅPNET", GAMLE_VINDUET, "videre"], ut.stdout + ut.stderr
        assert "\x1b" not in ut.stdout and LENKEN not in ut.stdout and "127.0.0.1" not in ut.stdout
        assert [l for l in linjene if "localhost" in l or "8000" in l] == [GAMLE_VINDUET]

    def test_kan_lenke_er_nei_uten_windows_terminal_og_uten_konsoll(self, tmp_path):
        """Ville feilet hvis lenken ble skrevet uten Windows Terminal, eller
        når utskriften går til en fil eller et rør, som i CI."""
        for wt in (None, "falsk-økt"):
            ut = _ps(f". '{SNARVEI}'; Write-Host (Kan-Lenke)", {"WT_SESSION": wt})
            assert ut.stdout.strip() == "False", ut.stdout + ut.stderr

    def test_lenken_ogsaa_uten_nettleser(self, tmp_path):
        """Ville feilet hvis lenken manglet når nettleseren ikke åpnes (CI)."""
        ut, _, _ = _snarvei(tmp_path, OSE_START_UTEN_NETTLESER="1")
        assert "FALSK NETTLESER" not in ut.stdout and GAMLE_VINDUET in ut.stdout

    def test_ingenting_naar_appen_har_stoppet(self, tmp_path):
        """Ville feilet hvis snarveien, nettleseren eller lenken kom når appen
        alt hadde stoppet (gjennomgangen av 3.6, ECH2), eller nettleseren og
        lenken kom når den stoppet mens snarveien ble laget."""
        ut, _, skrivebord = _snarvei(tmp_path, kjoerer="{ $false }")
        assert ut.stdout.strip() == "videre" and not list(skrivebord.iterdir()), ut.stdout
        ut, _, _ = _snarvei(tmp_path / "to", kjoerer="{ $script:n++; $script:n -le 1 }")
        assert "FALSK NETTLESER" not in ut.stdout and LENKEN not in ut.stdout and "videre" in ut.stdout
        assert GAMLE_VINDUET not in ut.stdout

    def test_en_feil_i_snarveien_aapner_nettleseren_likevel(self, tmp_path):
        """Ville feilet hvis en feil i snarveien stoppet appen eller
        nettleseren (gjennomgangen av 3.7, ECH6)."""
        ut, _, _ = _snarvei(tmp_path, foer="function Lag-Snarvei { throw 'falsk feil' };")
        tekst = ut.stdout
        assert ut.returncode == 0, tekst + ut.stderr
        assert "Snarveien kunne ikke lages: falsk feil Appen kjører som før." in tekst
        assert tekst.index("Snarveien kunne ikke lages") < tekst.index("FALSK NETTLESER ÅPNET")

    def test_ci_lager_ingen_snarvei(self, tmp_path):
        """Ville feilet hvis OSE_START_SVAR_JA=1 (CI) laget en snarvei."""
        _, _, skrivebord = _snarvei(tmp_path, OSE_START_SVAR_JA="1", OSE_START_UTEN_NETTLESER="1")
        assert not list(skrivebord.iterdir())


class TestVertsnavnet:
    """AK12 og AK13: appen svarer på ose-signal.localhost:8000, og fanen
    heter «OSE Signal». Ventes grønne også før rettingen."""

    def test_forsiden_i_demoen(self, klient):  # noqa: F811
        svar = klient.get("/", base_url=ADRESSEN)
        assert svar.status_code == 200
        assert "<title>OSE Signal</title>" in svar.get_data(as_text=True)

    def test_forsiden_i_den_ekte(self, ekte):  # noqa: F811
        svar = ekte.get("/", base_url=ADRESSEN)
        assert svar.status_code == 200
        assert "<title>OSE Signal</title>" in svar.get_data(as_text=True)

    def test_bryteren_godtar_origin_med_vertsnavnet(self, klient):  # noqa: F811
        """Ville feilet hvis bryteren for KI-teksten avviste skjemaet fra
        siden når den er åpnet på vertsnavnet. En annen side avvises fortsatt."""
        svar = klient.post("/ki", base_url=ADRESSEN, headers={"Origin": ADRESSEN}, data={"til": "av"})
        assert svar.status_code in (302, 303), svar.status_code
        annen = klient.post("/ki", base_url=ADRESSEN, headers={"Origin": "http://annen.localhost:8000"}, data={})
        assert annen.status_code == 403

    @pytest.mark.parametrize("rute", ["/min-liste/merk", "/aksje/EQNR.OL/notat", "/innstillinger"])
    def test_stjernen_notatene_og_innstillingene_godtar_origin_med_vertsnavnet(self, klient, rute):  # noqa: F811
        """TH7 i gjennomgangen 14.12 (lav). Stjernen, notatene og
        innstillingene har samme sjekk av Origin som bryteren. Ville feilet
        hvis en av dem avviste skjemaet fra siden når den er åpnet på
        vertsnavnet, eller godtok en annen side. Skjemaet er tomt, så ingenting
        skrives."""
        egen = klient.post(rute, base_url=ADRESSEN, headers={"Origin": ADRESSEN}, data={})
        assert egen.status_code != 403, egen.status_code
        annen = klient.post(rute, base_url=ADRESSEN, headers={"Origin": "http://annen.localhost:8000"}, data={})
        assert annen.status_code == 403

    def test_waitress_svarer_med_vertsnavnet(self, klient):  # noqa: F811
        """Ville feilet hvis waitress avviste vertsnavnet, slik den ekte
        webserveren i startskriptene ville gjort."""
        from waitress import create_server

        tjener = create_server(app_modul.app, host="127.0.0.1", port=0, threads=2)
        traad = threading.Thread(target=tjener.run, daemon=True)
        traad.start()
        try:
            forbindelse = http.client.HTTPConnection("127.0.0.1", tjener.effective_port, timeout=30)
            forbindelse.request("GET", "/", headers={"Host": "ose-signal.localhost:8000"})
            svar = forbindelse.getresponse()
            html = svar.read().decode("utf-8")
            forbindelse.close()
            assert svar.status == 200 and "<title>OSE Signal</title>" in html
        finally:
            tjener.close()
            tjener.task_dispatcher.shutdown()
            traad.join(10)


class _Ollama(BaseHTTPRequestHandler):
    """En falsk Ollama. merke: svarer bare når fila finnes, som den falske
    ollama serve lager. linjene: det /api/pull gir. pause: etter så mange
    linjer sover den, som en henting der ingenting kommer. gjenta: etter
    linjene sendes den siste om igjen, som Ollama gjør når hentingen står
    stille."""

    modeller: list = []
    merke: Path | None = None
    linjene: list = []
    pause: int | None = None
    gjenta: bool = False
    kall: list = []

    def _svarer(self) -> bool:
        return self.merke is None or self.merke.exists()

    def do_GET(self):  # noqa: N802
        if not self._svarer():
            self.send_response(503)
            self.end_headers()
            return
        data = json.dumps({"models": [{"name": m, "model": m} for m in self.modeller]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):  # noqa: N802
        lengde = int(self.headers.get("Content-Length") or 0)
        kropp = json.loads(self.rfile.read(lengde) or b"{}")
        type(self).kall.append((self.path, kropp))
        if not self._svarer() or self.path != "/api/pull":
            self.send_response(404)
            self.end_headers()
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/x-ndjson")
        self.end_headers()
        try:
            for i, linje in enumerate(self.linjene):
                if self.pause is not None and i == self.pause:
                    time.sleep(4)
                    return
                self.wfile.write((json.dumps(linje) + "\n").encode())
                self.wfile.flush()
            if self.gjenta:
                for _ in range(20):
                    time.sleep(0.2)
                    self.wfile.write((json.dumps(self.linjene[-1]) + "\n").encode())
                    self.wfile.flush()
                return
        except OSError:
            return
        if any(l.get("status") == "success" for l in self.linjene):
            type(self).modeller = ["gemma4:e4b"]

    def log_message(self, *_):
        pass


def _hentingen(total=1000, steg=100) -> list[dict]:
    linjer = [{"status": "pulling manifest"}]
    linjer += [
        {"status": "pulling abc", "digest": "sha256:abc", "total": total, "completed": c}
        for c in range(0, total + 1, steg)
    ]
    return [*linjer, {"status": "verifying sha256 digest"}, {"status": "success"}]


# Den falske ollama: skriver kallet til loggen, og ollama serve lager merket
# som gjør at den falske Ollama svarer. Med OSE_TEST_SERVE_VENT venter
# ollama serve så mange sekunder før den avslutter, som en Ollama som kjører
# uten å svare. Uten avslutter den med en gang, som en Ollama som krasjer
# eller ikke får porten (T3 i gjennomgangen 14.12). Med OSE_TEST_SERVE_MAPPE
# skriver ollama serve arbeidsmappa si dit, før merket (T4). Med
# OSE_TEST_SERVE_VERT skriver den OLLAMA_HOST dit, adressen og porten den
# ville lyttet på (T1, gruppens svar 14.12).
OLLAMA = (
    "@echo off\r\n"
    'echo ollama %*>>"%OSE_TEST_LOGG%"\r\n'
    'if "%1"=="serve" if not "%OSE_TEST_SERVE_MAPPE%"=="" cd > "%OSE_TEST_SERVE_MAPPE%"\r\n'
    'if "%1"=="serve" if not "%OSE_TEST_SERVE_VERT%"=="" echo %OLLAMA_HOST%> "%OSE_TEST_SERVE_VERT%"\r\n'
    'if "%1"=="serve" if not "%OSE_TEST_SERVE_MERKE%"=="" type nul > "%OSE_TEST_SERVE_MERKE%"\r\n'
    'if "%1"=="serve" if not "%OSE_TEST_SERVE_VENT%"=="" '
    'powershell -NoProfile -NonInteractive -Command "Start-Sleep -Seconds %OSE_TEST_SERVE_VENT%"\r\n'
    "exit /b 0\r\n"
)


def _zip_fila() -> bytes:
    """En zip-fil med den falske ollama, der ollama.exe ligger i den ekte."""
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        z.writestr("ollama.cmd", OLLAMA)
        z.writestr("lib/ollama/les-meg.txt", "falsk")
    return data.getvalue()


class _Zip(BaseHTTPRequestHandler):
    """Den falske zip-fila fra GitHub. status: 404 gir en feil. pause: halve
    fila, så ingenting. data: det som sendes. omdiriger: svarer 302 til
    /objects/… først, som GitHub gjør (TH4 i gjennomgangen 14.12)."""

    data: bytes = b""
    status: int = 200
    pause: bool = False
    omdiriger: bool = False
    kall: list = []

    def do_GET(self):  # noqa: N802
        type(self).kall.append(self.path)
        if self.omdiriger and not self.path.startswith("/objects/"):
            self.send_response(302)
            self.send_header("Location", f"/objects{self.path}")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        if self.status != 200:
            self.send_response(self.status)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/zip")
        self.send_header("Content-Length", str(len(self.data)))
        self.end_headers()
        try:
            if self.pause:
                self.wfile.write(self.data[: len(self.data) // 2])
                self.wfile.flush()
                time.sleep(4)
                return
            self.wfile.write(self.data)
        except OSError:
            return

    def log_message(self, *_):
        pass


def _tjener(klasse):
    tjener = ThreadingHTTPServer(("127.0.0.1", 0), klasse)
    tjener.daemon_threads = True
    threading.Thread(target=tjener.serve_forever, daemon=True).start()
    return tjener, f"http://127.0.0.1:{tjener.server_address[1]}"


@pytest.fixture
def ollama():
    klasse = type(
        "FalskOllama",
        (_Ollama,),
        {"modeller": [], "merke": None, "linjene": _hentingen(), "pause": None, "gjenta": False, "kall": []},
    )
    tjener, url = _tjener(klasse)
    yield klasse, url
    tjener.shutdown()
    tjener.server_close()


@pytest.fixture
def zipen():
    klasse = type(
        "FalskZip", (_Zip,), {"data": _zip_fila(), "status": 200, "pause": False, "omdiriger": False, "kall": []}
    )
    tjener, url = _tjener(klasse)
    yield klasse, f"{url}/ollama-windows-amd64.zip"
    tjener.shutdown()
    tjener.server_close()


def _tilby(tmp_path, ollama_url, zip_url, *, ollama_finnes=False, ledig="100000000000", kommando=None, **valg):
    """Kjører Tilby-KI fra ki-modell.ps1 som start.ps1 gjør, med brukermappa,
    LOCALAPPDATA og Program Files i tmp_path, så ingen ekte Ollama finnes,
    startes eller hentes. Gir utskriften, rota og kallene til den falske
    ollama."""
    rot = tmp_path / "rot"
    rot.mkdir(exist_ok=True)
    bin_ = tmp_path / "bin"
    bin_.mkdir(exist_ok=True)
    for mappe in ("lad", "hjem", "pf"):
        (tmp_path / mappe).mkdir(exist_ok=True)
    if ollama_finnes:
        (bin_ / "ollama.cmd").write_text(OLLAMA, encoding="ascii", newline="")
    system = os.environ.get("SystemRoot", r"C:\Windows")
    miljoe = {
        "PATH": f"{bin_};{system}\\System32;{system}\\System32\\WindowsPowerShell\\v1.0",
        "PATHEXT": ".COM;.EXE;.BAT;.CMD",
        "OS": "Windows_NT",
        "LOCALAPPDATA": str(tmp_path / "lad"),
        "USERPROFILE": str(tmp_path / "hjem"),
        "ProgramFiles": str(tmp_path / "pf"),
        "OLLAMA_MODELS": None,
        "OSE_KI_TJENESTE": valg.get("tjeneste"),
        "OSE_KI_OLLAMA_URL": None,
        "OSE_START_OLLAMA_URL": ollama_url,
        "OSE_START_OLLAMA_ZIP": zip_url,
        "OSE_START_KI_GRENSE": valg.get("grense", "5"),
        "OSE_START_LEDIG": ledig,
        "OSE_START_SVAR_JA": valg.get("ja", ""),
        "OSE_START_KI": valg.get("ki", ""),
        "OSE_START_UTEN_INSTALLASJON": valg.get("uten_installasjon", ""),
        "OSE_START_UTEN_NETTLESER": "1",
        "OSE_TEST_LOGG": str(tmp_path / "logg.txt"),
        "OSE_TEST_SERVE_MERKE": valg.get("merke", ""),
        "OSE_TEST_SERVE_VENT": valg.get("vent", ""),
        "OSE_TEST_SERVE_MAPPE": valg.get("mappe", ""),
        "OSE_TEST_SERVE_VERT": valg.get("vert", ""),
        # T1: en OLLAMA_HOST i brukerens miljø velger ikke porten.
        "OLLAMA_HOST": valg.get("ollama_host"),
    }
    skript = (
        "$ErrorActionPreference = 'Stop'; [Console]::OutputEncoding = [Text.Encoding]::UTF8; "
        f". '{KI}'; {(kommando or "Tilby-KI '‹rot›'").replace('‹rot›', str(rot))}; Write-Host 'appen starter'"
    )
    ut = _ps(skript, miljoe, "")
    logg = tmp_path / "logg.txt"
    kall = logg.read_text(encoding="utf-8", errors="replace").splitlines() if logg.exists() else []
    return ut, rot, [k.strip() for k in kall]


def _linjene(ut) -> list[str]:
    return [l for l in ut.stdout.splitlines() if l.strip()]


# Gruppens svar 14.12 kl. 02:05 (spørsmål 12): Ki-Forbered avgjør, uten å
# skrive eller hente noe, om Gemma hentes, så takke-setningen bare nevner
# Gemma da.
FORBERED = "$ki = Ki-Forbered '‹rot›'; Write-Host \"HENTER $(Ki-HenterGemma $ki)\""


@WINDOWS
class TestGemmaITakken:
    @pytest.mark.parametrize(
        "tilfelle",
        [
            "ny_maskin",
            "ollama_uten_modellen",
            "modellen_er_der",
            "annen_tjeneste",
            "nei_fra_foer",
            "plassen_mangler",
            "uten_installasjon",
        ],
    )
    def test_ki_forbered_sier_om_gemma_hentes(self, tmp_path, ollama, tilfelle):
        """Ville feilet hvis takke-setningen nevnte Gemma når Gemma ikke
        hentes: en annen tjeneste i .env, svar 3 fra før, modellen er der,
        plassen mangler, eller OSE_START_UTEN_INSTALLASJON=1. Og hvis
        Ki-Forbered skrev, hentet eller startet noe."""
        klasse, url = ollama
        valg = {}
        if tilfelle == "ny_maskin":
            url = "http://127.0.0.1:9"
        elif tilfelle == "modellen_er_der":
            klasse.modeller = ["gemma4:e4b"]
        elif tilfelle == "annen_tjeneste":
            valg["tjeneste"] = "gemini"
        elif tilfelle == "nei_fra_foer":
            (tmp_path / "rot" / "data").mkdir(parents=True)
            (tmp_path / "rot" / "data" / "ki-nei-ekte").write_text("", encoding="utf-8")
        elif tilfelle == "plassen_mangler":
            valg["ledig"] = "1000"
        elif tilfelle == "uten_installasjon":
            valg["uten_installasjon"] = "1"
        henter = tilfelle in ("ny_maskin", "ollama_uten_modellen")
        ut, _, kall = _tilby(tmp_path, url, "http://127.0.0.1:9/ingen.zip", kommando=FORBERED, **valg)
        assert _linjene(ut) == [f"HENTER {henter}", "appen starter"], ut.stdout + ut.stderr
        assert kall == [] and klasse.kall == []


@WINDOWS
class TestKIInstallasjonen:
    """AK3–AK6 og AK17 med en falsk zip-fil, en falsk ollama og en falsk Ollama."""

    def test_ny_maskin_henter_ollama_som_zip_starter_den_og_henter_gemma(self, tmp_path, ollama, zipen):
        """Ville feilet hvis vinduet spurte, brukte et installasjonsprogram,
        ikke pakket ut Ollama i brukermappa, ikke startet den, eller ikke
        hentet Gemma med framdrift i vanlige ord."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        ut, rot, kall = _tilby(tmp_path, url, zip_url, merke=str(klasse.merke))
        tekst = ut.stdout
        assert ut.returncode == 0 and tekst.rstrip().endswith("appen starter"), tekst + ut.stderr
        assert "Skriv 1, 2 eller 3" not in tekst and "trykk Enter" not in tekst and TILLATELSEN not in tekst
        rekkefoelgen = [
            INNLEDNINGEN,
            HENTER_OLLAMA,
            f"Henter Ollama … 0{HARDT}%",
            f"Henter Ollama … 100{HARDT}%",
            "Pakker ut Ollama …",
            "Starter Ollama i bakgrunnen …",
            f"Henter Gemma … 0{HARDT}%",
            f"Henter Gemma … 50{HARDT}%",
            f"Henter Gemma … 100{HARDT}%",
            "Gemma er hentet. Hentingen lager KI-teksten med den, og ingenting sendes ut.",
        ]
        plassene = [tekst.index(t) for t in rekkefoelgen]
        assert plassene == sorted(plassene), tekst
        for prosent in (0, 50, 100):
            assert tekst.count(f"Henter Gemma … {prosent}{HARDT}%") == 1, tekst
        assert f"Henter Gemma … 5{HARDT}%" not in tekst and "Henter Gemma … 50 %" not in tekst
        assert kall == ["ollama serve"], kall
        assert zip_klasse.kall == ["/ollama-windows-amd64.zip"]
        mappa = tmp_path / "lad" / "OSE Signal"
        assert sorted(p.name for p in mappa.iterdir()) == ["Ollama"]
        assert (mappa / "Ollama" / "ollama.cmd").exists() and (mappa / "Ollama" / "lib" / "ollama").is_dir()
        assert [k for k, _ in klasse.kall] == ["/api/pull"] and klasse.kall[0][1]["model"] == "gemma4:e4b"
        assert sorted(p.name for p in (rot / "data").iterdir()) == ["ki-modell-klar"]

    def test_ollama_som_svarer_henter_bare_gemma(self, tmp_path, ollama, zipen):
        """Ville feilet hvis Ollama ble hentet eller startet når den svarer,
        for eksempel i Docker."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        ut, _, kall = _tilby(tmp_path, url, zip_url)
        assert kall == [] and zip_klasse.kall == [] and "Gemma er hentet." in ut.stdout, ut.stdout + ut.stderr
        assert "Henter Ollama" not in ut.stdout and "Starter Ollama" not in ut.stdout

    def test_framdriften_kommer_for_hvert_femte_prosent(self, tmp_path, ollama, zipen):
        """TH3 i gjennomgangen 14.12 (lav). Ville feilet hvis framdriften kom
        for hvert tiende eller hvert annet prosent, hoppet over et steg, kom to
        ganger eller gikk bakover. Hentingen går i steg på 3 %, så hvert steg
        på 5 % nås."""
        klasse, url = ollama
        _, zip_url = zipen
        biter = [
            {"status": "pulling abc", "digest": "sha256:abc", "total": 1000, "completed": c}
            for c in [*range(0, 1000, 30), 1000]
        ]
        klasse.linjene = [{"status": "pulling manifest"}, *biter, {"status": "success"}]
        ut, _, _ = _tilby(tmp_path, url, zip_url)
        prosentene = [int(p) for p in re.findall(rf"Henter Gemma … (\d+){HARDT}%", ut.stdout)]
        assert prosentene == list(range(0, 101, 5)), ut.stdout + ut.stderr

    def test_ingenting_naar_ollama_har_modellen(self, tmp_path, ollama, zipen):
        """Ville feilet hvis vinduet skrev, hentet eller startet noe når Gemma
        er der, eller ikke skrev merket for siden."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        klasse.modeller = ["gemma4:e4b"]
        ut, rot, kall = _tilby(tmp_path, url, zip_url)
        assert _linjene(ut) == ["appen starter"], ut.stdout + ut.stderr
        assert kall == [] and klasse.kall == [] and zip_klasse.kall == []
        assert sorted(p.name for p in (rot / "data").iterdir()) == ["ki-modell-klar"]

    def test_en_stoppet_ollama_med_modellen_startes_uten_noe_annet(self, tmp_path, ollama, zipen):
        """Ville feilet hvis en Ollama som er installert, men stoppet, ikke
        ble startet, eller vinduet hentet noe når den har modellen."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        klasse.modeller = ["gemma4:e4b"]
        ut, rot, kall = _tilby(tmp_path, url, zip_url, ollama_finnes=True, merke=str(klasse.merke))
        assert _linjene(ut) == ["Starter Ollama i bakgrunnen …", "appen starter"], ut.stdout + ut.stderr
        assert kall == ["ollama serve"] and klasse.kall == [] and zip_klasse.kall == []
        assert (rot / "data" / "ki-modell-klar").exists()

    @pytest.mark.parametrize("hvor", ["fra_foer", "fra_zip"])
    def test_serve_har_ki_mappa_som_arbeidsmappe(self, tmp_path, ollama, zipen, hvor):
        """T4 i gjennomgangen 14.12. Ville feilet hvis ollama serve arvet
        mappa vinduet står i, så app-mappa ikke kan slettes eller flyttes før
        brukeren logger av, eller hvis Ki-mappa ikke ble laget når Ollama er
        fra før."""
        klasse, url = ollama
        _, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        if hvor == "fra_foer":
            klasse.modeller = ["gemma4:e4b"]
        mappa = tmp_path / "serve.mappe"
        ut, _, kall = _tilby(
            tmp_path, url, zip_url, ollama_finnes=hvor == "fra_foer", merke=str(klasse.merke), mappe=str(mappa)
        )
        assert kall == ["ollama serve"], kall + [ut.stdout, ut.stderr]
        arbeidsmappa = mappa.read_text(encoding="utf-8", errors="replace").strip()
        ki_mappa = tmp_path / "lad" / "OSE Signal"
        assert os.path.normcase(arbeidsmappa.rstrip("\\")) == os.path.normcase(str(ki_mappa)), arbeidsmappa
        assert ki_mappa.is_dir()

    def test_feiler_gemma_starter_appen_med_en_linje_og_neste_start_proever_igjen(self, tmp_path, ollama, zipen):
        """AK6. Ville feilet hvis en feil fra Ollama stoppet vinduet, ble husket
        som nei, eller linja ikke sa at KI-teksten kommer når Gemma er klar."""
        klasse, url = ollama
        _, zip_url = zipen
        klasse.linjene = [{"status": "pulling manifest"}, {"error": "no space left on device"}]
        ut, rot, _ = _tilby(tmp_path, url, zip_url)
        assert ut.returncode == 0 and ut.stdout.rstrip().endswith("appen starter"), ut.stdout + ut.stderr
        linja = (
            "Gemma ble ikke hentet (no space left on device). Sjekk at maskinen er koblet til nettet, "
            f"og at det er plass på disken. {SENERE}"
        )
        assert linja in ut.stdout, ut.stdout
        assert not (rot / "data").exists()
        klasse.linjene = _hentingen()
        ut, rot, _ = _tilby(tmp_path, url, zip_url)
        assert "Gemma er hentet." in ut.stdout and (rot / "data" / "ki-modell-klar").exists(), ut.stdout

    def test_en_henting_som_slutter_for_tidlig(self, tmp_path, ollama, zipen):
        """Ville feilet hvis en henting uten «success» ble regnet som ferdig."""
        klasse, url = ollama
        _, zip_url = zipen
        klasse.linjene = _hentingen()[:-2]
        ut, rot, _ = _tilby(tmp_path, url, zip_url)
        assert "Gemma ble ikke hentet (hentingen sluttet før den var ferdig)." in ut.stdout, ut.stdout + ut.stderr
        assert "Gemma er hentet." not in ut.stdout and not (rot / "data").exists()

    @pytest.mark.parametrize("hvordan", ["ingenting", "samme_linje"])
    def test_gemma_som_staar_stille_gaar_videre_etter_grensen(self, tmp_path, ollama, zipen, hvordan):
        """AK4. Ville feilet hvis vinduet ventet uten grense på en henting der
        ingenting kommer, eller der Ollama sender den samme linja om igjen,
        eller ikke sa hva som mangler."""
        klasse, url = ollama
        _, zip_url = zipen
        if hvordan == "ingenting":
            klasse.pause = 2
        else:
            klasse.linjene = _hentingen()[:3]
            klasse.gjenta = True
        start = time.monotonic()
        ut, rot, _ = _tilby(tmp_path, url, zip_url, grense="1")
        assert time.monotonic() - start < 30
        assert f"Gemma har ikke kommet videre på 1 sekunder. {SENERE}" in ut.stdout, ut.stdout + ut.stderr
        assert ut.stdout.rstrip().endswith("appen starter") and not (rot / "data").exists()

    def test_ollama_som_ikke_starter_gaar_videre_etter_grensen(self, tmp_path, ollama, zipen):
        """AK4. Ville feilet hvis vinduet ventet uten grense på Ollama, eller
        hentet Gemma når Ollama ikke svarte. ollama serve kjører her uten å
        svare (T3 i gjennomgangen 14.12)."""
        klasse, url = ollama
        _, zip_url = zipen
        klasse.merke = tmp_path / "kommer-aldri"
        ut, _, kall = _tilby(tmp_path, url, zip_url, ollama_finnes=True, grense="1", vent="5")
        assert kall == ["ollama serve"], kall
        assert f"Ollama har ikke startet etter 1 sekunder. {SENERE}" in ut.stdout, ut.stdout + ut.stderr
        assert klasse.kall == [] and ut.stdout.rstrip().endswith("appen starter")

    @pytest.mark.parametrize("hvor", ["ki_forbered", "ki_installer"])
    def test_ollama_som_stopper_med_en_gang_gaar_videre_med_en_gang(self, tmp_path, ollama, zipen, hvor):
        """T3 i gjennomgangen 14.12. Ville feilet hvis vinduet ventet hele
        grensen på en ollama serve som alt har avsluttet (porten er tatt, eller
        den krasjer), i Ki-Forbered før boksen med nøkkelen (Ollama fra før)
        eller i Ki-Installer (zip-fila), eller ikke sa det på én linje. Med
        koden før rettingen venter vinduet hele grensen på 45 sekunder."""
        klasse, url = ollama
        _, zip_url = zipen
        klasse.merke = tmp_path / "kommer-aldri"
        start = time.monotonic()
        ut, _, kall = _tilby(tmp_path, url, zip_url, ollama_finnes=hvor == "ki_forbered", grense="45")
        tiden = time.monotonic() - start
        assert kall == ["ollama serve"], kall
        assert f"Ollama stoppet med en gang den ble startet. {SENERE}" in ut.stdout, ut.stdout + ut.stderr
        assert "Ollama har ikke startet" not in ut.stdout, ut.stdout
        assert tiden < 20, tiden
        assert klasse.kall == [] and ut.stdout.rstrip().endswith("appen starter")

    def test_zip_fila_bak_en_omdirigering(self, tmp_path, ollama, zipen):
        """TH4 i gjennomgangen 14.12 (lav). GitHub svarer 302 til
        objects.githubusercontent.com. Ville feilet hvis Ki-Last ikke fulgte
        omdirigeringen (AllowAutoRedirect = $false)."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        zip_klasse.omdiriger = True
        ut, _, kall = _tilby(tmp_path, url, zip_url, merke=str(klasse.merke))
        assert zip_klasse.kall == ["/ollama-windows-amd64.zip", "/objects/ollama-windows-amd64.zip"], zip_klasse.kall
        assert kall == ["ollama serve"] and "Gemma er hentet." in ut.stdout, ut.stdout + ut.stderr
        assert (tmp_path / "lad" / "OSE Signal" / "Ollama" / "ollama.cmd").exists()

    @pytest.mark.parametrize(
        ("arkitektur", "w6432", "ventet"),
        [("AMD64", "", "amd64"), ("ARM64", "", "arm64"), ("x86", "ARM64", "arm64"), ("x86", "AMD64", "amd64")],
    )
    def test_zip_fila_for_arkitekturen(self, arkitektur, w6432, ventet):
        """TH4 i gjennomgangen 14.12 (lav), andre del. Ville feilet hvis en
        maskin med ARM fikk zip-fila for amd64, også når PowerShell kjører som
        32-biters prosess (PROCESSOR_ARCHITEW6432), eller omvendt. Valget er
        delt ut i Ki-ZipUrl, fordi OSE_START_OLLAMA_ZIP hopper over det i de
        andre testene."""
        ut = _ps(f". '{KI}'; Write-Host (Ki-ZipUrl '{arkitektur}' '{w6432}')", {"OSE_START_OLLAMA_ZIP": None}, "")
        adressen = f"https://github.com/ollama/ollama/releases/download/v0.40.22/ollama-windows-{ventet}.zip"
        assert ut.stdout.strip() == adressen, ut.stdout + ut.stderr
        testene = _ps(f". '{KI}'; Write-Host (Ki-ZipUrl '{arkitektur}' '{w6432}')", {"OSE_START_OLLAMA_ZIP": "x"}, "")
        assert testene.stdout.strip() == "x", testene.stdout + testene.stderr

    def test_ledig_plass_paa_en_ekte_disk(self, tmp_path):
        """TH5 i gjennomgangen 14.12 (lav). OSE_START_LEDIG erstatter
        DriveInfo i de andre testene. Ville feilet hvis Ki-Ledig ga
        størrelsen på disken (TotalSize) i stedet for den ledige plassen, eller
        ikke et tall. Modellene på en annen disk enn Ki-mappa er ikke prøvd."""
        disk = tmp_path.drive
        skript = (
            f". '{KI}'; $l = Ki-Ledig '{disk}'; $t = (New-Object IO.DriveInfo '{disk}\\').TotalSize; "
            "Write-Host ($l -is [double]) ($l -gt 0) ($l -lt $t)"
        )
        ut = _ps(skript, {"OSE_START_LEDIG": None}, "")
        assert ut.stdout.split() == ["True", "True", "True"], ut.stdout + ut.stderr

    def test_zip_fila_som_ikke_finnes_gir_linja(self, tmp_path, ollama, zipen):
        """Ville feilet hvis en feil fra GitHub stoppet vinduet, eller noe ble
        liggende igjen."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        zip_klasse.status = 404
        ut, _, kall = _tilby(tmp_path, url, zip_url)
        linja = next((l for l in ut.stdout.splitlines() if l.startswith("Ollama ble ikke hentet (")), "")
        assert "404" in linja, ut.stdout + ut.stderr
        assert linja.endswith(f"). Sjekk at maskinen er koblet til nettet, og at det er plass på disken. {SENERE}")
        assert kall == [] and klasse.kall == [] and ut.stdout.rstrip().endswith("appen starter")
        assert not list((tmp_path / "lad" / "OSE Signal").iterdir())

    def test_zip_fila_som_staar_stille_gaar_videre_etter_grensen(self, tmp_path, ollama, zipen):
        """AK4. Ville feilet hvis vinduet ventet uten grense på zip-fila, eller
        en halv zip-fil ble liggende."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        zip_klasse.data = b"x" * 3_000_000
        zip_klasse.pause = True
        start = time.monotonic()
        ut, _, kall = _tilby(tmp_path, url, zip_url, grense="1")
        assert time.monotonic() - start < 30
        assert f"Ollama har ikke kommet videre på 1 sekunder. {SENERE}" in ut.stdout, ut.stdout + ut.stderr
        assert kall == [] and not list((tmp_path / "lad" / "OSE Signal").iterdir())

    def test_en_zip_fil_som_ikke_kan_pakkes_ut(self, tmp_path, ollama, zipen):
        """Ville feilet hvis en ødelagt zip-fil stoppet vinduet, eller ble
        liggende."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        zip_klasse.data = b"ikke en zip-fil"
        ut, _, kall = _tilby(tmp_path, url, zip_url)
        linja = next((l for l in ut.stdout.splitlines() if l.startswith("Ollama kunne ikke pakkes ut (")), "")
        assert linja.endswith(f"). Sjekk at det er plass på disken. {SENERE}"), ut.stdout + ut.stderr
        assert kall == [] and not list((tmp_path / "lad" / "OSE Signal").iterdir())

    def test_for_lite_plass_henter_ingenting_og_neste_start_proever_igjen(self, tmp_path, ollama, zipen):
        """AK17 (svaret kl. 00:28). Ville feilet hvis vinduet hentet noe uten
        plass, skrev mer enn én linje, stoppet appen eller husket det, eller
        hvis neste start med nok plass ikke hentet."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        disk = tmp_path.drive
        ut, rot, kall = _tilby(tmp_path, url, zip_url, merke=str(klasse.merke), ledig="1000000000")
        linja = (
            f"Det er ikke nok ledig plass til Ollama og Gemma: de trenger om lag 15,3 GB på {disk}, "
            f"og der er 1,0 GB ledig. {SENERE}"
        )
        assert _linjene(ut) == [linja, "appen starter"], ut.stdout + ut.stderr
        assert kall == [] and klasse.kall == [] and zip_klasse.kall == []
        assert not (rot / "data").exists() and not (tmp_path / "lad" / "OSE Signal").exists()
        ut, rot, kall = _tilby(tmp_path, url, zip_url, merke=str(klasse.merke))
        assert "Gemma er hentet." in ut.stdout and kall == ["ollama serve"], ut.stdout + ut.stderr
        assert (rot / "data" / "ki-modell-klar").exists()

    def test_naar_ollama_finnes_trengs_bare_plass_til_gemma(self, tmp_path, ollama, zipen):
        """Ville feilet hvis grensen regnet med Ollama når den alt svarer, eller
        ikke stoppet hentingen av Gemma uten plass."""
        klasse, url = ollama
        _, zip_url = zipen
        ut, _, _ = _tilby(tmp_path, url, zip_url, ledig="5000000000")
        linja = (
            f"Det er ikke nok ledig plass til Ollama og Gemma: de trenger om lag 9,5 GB på {tmp_path.drive}, "
            f"og der er 5,0 GB ledig. {SENERE}"
        )
        assert _linjene(ut) == [linja, "appen starter"] and klasse.kall == [], ut.stdout + ut.stderr
        ut, _, _ = _tilby(tmp_path, url, zip_url, ledig="10000000000")
        assert "Gemma er hentet." in ut.stdout, ut.stdout + ut.stderr

    def test_uten_installasjon_i_testene(self, tmp_path, ollama, zipen):
        """Ville feilet hvis OSE_START_UTEN_INSTALLASJON=1 kunne hente Ollama
        eller Gemma."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        ut, _, kall = _tilby(tmp_path, url, zip_url, uten_installasjon="1")
        assert f"Ollama er ikke installert (OSE_START_UTEN_INSTALLASJON=1). {SENERE}" in ut.stdout, ut.stdout
        assert kall == [] and zip_klasse.kall == [] and klasse.kall == []
        klasse.merke = None
        ut, _, _ = _tilby(tmp_path, url, zip_url, uten_installasjon="1")
        assert f"Gemma er ikke hentet (OSE_START_UTEN_INSTALLASJON=1). {SENERE}" in ut.stdout, ut.stdout
        assert klasse.kall == []

    def test_ci_henter_ingenting(self, tmp_path, ollama, zipen):
        """Ville feilet hvis OSE_START_SVAR_JA=1 (CI) hentet noe, og hvis
        OSE_START_KI=1 ikke slo installasjonen på igjen."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        ut, rot, kall = _tilby(tmp_path, url, zip_url, ja="1")
        assert _linjene(ut) == ["appen starter"] and klasse.kall == [] and not (rot / "data").exists()
        ut, _, _ = _tilby(tmp_path, url, zip_url, ja="1", ki="1")
        assert "Gemma er hentet." in ut.stdout, ut.stdout + ut.stderr

    def test_et_ikke_naa_fra_foer_gjelder(self, tmp_path, ollama, zipen):
        """Spørsmål 2. Ville feilet hvis et svar 3 fra før 8.47 ble overstyrt."""
        klasse, url = ollama
        _, zip_url = zipen
        (tmp_path / "rot" / "data").mkdir(parents=True)
        (tmp_path / "rot" / "data" / "ki-nei-ekte").write_text("nei", encoding="utf-8")
        ut, _, kall = _tilby(tmp_path, url, zip_url)
        assert kall == [] and klasse.kall == [] and _linjene(ut) == ["appen starter"]

    @pytest.mark.parametrize(
        "linjer",
        [
            "OSE_KI_TJENESTE=lokal\r\nOSE_KI_TJENESTE=av\r\n",
            "OSE_KI_TJENESTE=gemini # egen nøkkel\r\n",
            "export OSE_KI_TJENESTE=openai\r\n",
        ],
    )
    def test_env_leses_som_hentingen_leser_den(self, tmp_path, ollama, zipen, linjer):
        """Gjennomgangen av 3.7 (ECH2). Ville feilet hvis vinduet leste den
        første linja, en kommentar eller export annerledes enn python-dotenv,
        og hentet Gemma når hentingen har et annet valg."""
        from dotenv import dotenv_values

        klasse, url = ollama
        _, zip_url = zipen
        rot = tmp_path / "rot"
        rot.mkdir()
        (rot / ".env").write_bytes(linjer.encode("utf-8"))
        assert dotenv_values(rot / ".env")["OSE_KI_TJENESTE"] != "lokal"
        ut, _, _ = _tilby(tmp_path, url, zip_url)
        assert klasse.kall == [] and _linjene(ut) == ["appen starter"], ut.stdout + ut.stderr

    def test_miljoeet_gaar_foran_env(self, tmp_path, ollama, zipen):
        """Gjennomgangen av 3.7 (ECH3). Ville feilet hvis vinduet hentet Gemma
        når miljøet har en annen tjeneste."""
        klasse, url = ollama
        _, zip_url = zipen
        ut, _, _ = _tilby(tmp_path, url, zip_url, tjeneste="gemini")
        assert klasse.kall == [] and _linjene(ut) == ["appen starter"], ut.stdout + ut.stderr


# T5 (gruppens svar 14.12): ingen samlet tidsgrense, fordi tregt nett ikke er
# en feil. Vinduet viser kort framdrift med MB og prosent for Ollama og Gemma,
# og detaljene går til loggfila. Hardt mellomrom som tusenskille og foran %
# (regel 21).
GB2 = 2_000_000_000


def _zip_paa_to_mb() -> bytes:
    """Zip-fila med den falske ollama og 2 MB som ikke pakkes sammen."""
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        z.writestr("ollama.cmd", OLLAMA)
        z.writestr("lib/ollama/stor.bin", os.urandom(2_000_000), compress_type=zipfile.ZIP_STORED)
    return data.getvalue()


class TestFramdriftenMedMB:
    @WINDOWS
    @pytest.mark.parametrize(("byte", "ventet"), [(0, "0"), (999_999, "0"), (1_770_695_005, "1 770"), (9.5e9, "9 500")])
    def test_ki_mb(self, byte, ventet):
        """Ville feilet hvis MB ble rundet opp, så 100 % viste mer enn
        totalen, eller tusenskillet ikke var et hardt mellomrom."""
        ut = _ps(f". '{KI}'; Write-Host (Ki-MB {byte})", {}, "")
        assert ut.stdout.strip("\r\n") == ventet.replace(" ", HARDT), repr(ut.stdout) + ut.stderr

    @WINDOWS
    def test_ollama_og_gemma_viser_mb_og_prosent(self, tmp_path, ollama, zipen):
        """Ville feilet hvis framdriften for zip-fila eller for Gemma bare
        viste prosent, eller MB ikke fulgte prosenten."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        zip_klasse.data = _zip_paa_to_mb()
        mb = f"{len(zip_klasse.data) // 1_000_000}"
        klasse.merke = tmp_path / "serve.merke"
        klasse.linjene = _hentingen(total=GB2, steg=GB2 // 10)
        ut, _, _ = _tilby(tmp_path, url, zip_url, merke=str(klasse.merke))
        tekst = ut.stdout
        assert f"Henter Ollama … 0{HARDT}% (0 av {mb} MB)" in tekst, tekst + ut.stderr
        assert f"Henter Ollama … 100{HARDT}% ({mb} av {mb} MB)" in tekst, tekst
        for prosent, hentet in ((0, "0"), (50, f"1{HARDT}000"), (100, f"2{HARDT}000")):
            assert tekst.count(f"Henter Gemma … {prosent}{HARDT}% ({hentet} av 2{HARDT}000 MB)") == 1, tekst

    @WINDOWS
    def test_en_linje_etter_30_sekunder_uten_et_nytt_steg(self):
        """Tregt nett: hvert femte prosent kan ta minutter. Ville feilet hvis
        vinduet sto stille uten linje i mer enn 30 sekunder mens MB øker,
        skrev en linje uten at noe var hentet, eller gikk bakover."""
        skript = (
            f". '{KI}'; $s = Ki-NyFramdrift; "
            "Ki-Framdrift 'Gemma' 0 9.5e9 $s; "
            "Ki-Framdrift 'Gemma' 1e8 9.5e9 $s; "
            "$s.Tid = (Get-Date).AddSeconds(-31); Ki-Framdrift 'Gemma' 2e8 9.5e9 $s; "
            "$s.Tid = (Get-Date).AddSeconds(-31); Ki-Framdrift 'Gemma' 2e8 9.5e9 $s; "
            "Ki-Framdrift 'Gemma' 4.8e8 9.5e9 $s; "
            "Ki-Framdrift 'Gemma' 3e8 9.5e9 $s"
        )
        ut = _ps(skript, {}, "")
        assert _linjene(ut) == [
            f"Henter Gemma … 0{HARDT}% (0 av 9{HARDT}500 MB)",
            f"Henter Gemma … 2{HARDT}% (200 av 9{HARDT}500 MB)",
            f"Henter Gemma … 5{HARDT}% (480 av 9{HARDT}500 MB)",
        ], ut.stdout + ut.stderr

    @WINDOWS
    def test_detaljene_gaar_til_loggfila(self, tmp_path, ollama, zipen):
        """Svaret kl. 01:47 og T5. Ville feilet hvis adressen til zip-fila,
        stegene fra Ollama eller grunnen til en feil ikke sto i loggfila, eller
        sto i vinduet."""
        klasse, url = ollama
        _, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        logg = tmp_path / "start.log"
        kommando = f"$script:KiLogg = '{logg}'; Tilby-KI '‹rot›'"
        ut, _, _ = _tilby(tmp_path, url, zip_url, merke=str(klasse.merke), kommando=kommando)
        innhold = logg.read_text(encoding="utf-8")
        for detalj in (zip_url, "pulling manifest", "pulling abc", "success"):
            assert detalj in innhold, innhold
            assert detalj not in ut.stdout, ut.stdout
        klasse.linjene = [{"status": "pulling manifest"}, {"error": "no space left on device"}]
        klasse.modeller = []
        (tmp_path / "to").mkdir()
        ut, _, _ = _tilby(tmp_path / "to", url, zip_url, kommando=kommando.replace(str(logg), str(tmp_path / "to.log")))
        assert "no space left on device" in (tmp_path / "to.log").read_text(encoding="utf-8"), ut.stdout + ut.stderr

    def test_start_ps1_gir_loggfila_til_ki(self):
        """Ville feilet hvis KI-installasjonen ikke fikk loggfila før
        Ki-Forbered."""
        kode = _kode(PS1)
        linja = "$script:KiLogg = $Logg"
        assert kode.count(linja) == 1
        assert kode.index(linja) < kode.index("$ki = Ki-Forbered (Split-Path -Parent $PSScriptRoot)")

    def test_ingen_samlet_tidsgrense(self):
        """Svaret: tregt nett er ikke en feil. Ville feilet hvis grensen ble
        en samlet tid i stedet for 20 minutter uten framgang."""
        tekst = "\n".join(_kode(KI))
        assert "return 1200" in tekst and "Samlet" not in tekst and "TotalGrense" not in tekst

    def test_installasjonen_sier_mb_og_prosent(self):
        """Regel 19. Ville feilet hvis installasjonen ikke sa at vinduet viser
        MB og prosent, og at detaljene står i loggfila."""
        tekst = installasjonen()
        assert "MB og prosent" in tekst and "ingen samlet tidsgrense" in tekst


# T9 i gjennomgangen 14.12: linja for språkmodellen fra svaret 14.12
# kl. 02:05 kommer fra src/ki_last.py (story 8.51, flettet i 8fb0d8f6), som
# start.ps1 kaller etter KI-installasjonen og før hentingen.
LINJA_8_51 = "Starter språkmodellen Gemma … (første gang kan det ta noen minutter) … ferdig"
KI_LAST = "uv run python src/ki_last.py"


class TestLinjaForSpraakmodellen:
    def test_ki_last_har_gruppens_linje(self):
        """Ville feilet hvis linja i ki_last.py ikke var gruppens fra 02:05."""
        import ki_last

        assert ki_last.LINJA + "ferdig" == LINJA_8_51

    def test_start_ps1_kaller_ki_last_foer_hentingen(self):
        """Ville feilet hvis start.ps1 ikke lastet språkmodellen etter
        KI-installasjonen og før hentingen, i den ekte versjonen, eller lot
        en kode fra ki_last.py stoppe appen."""
        kode = _kode(PS1)
        assert kode.count(KI_LAST) == 1
        i = kode.index(KI_LAST)
        assert kode[i - 1] == "Ki-Installer $ki"
        assert kode[i + 1] == STEGENE[PS1][2]
        assert kode.index("Remove-Item Env:OSE_DEMO -ErrorAction SilentlyContinue") < i

    def test_mac_kaller_ikke_ki_last(self):
        """Mac henter ikke Gemma (svaret kl. 00:28). Ville feilet hvis Mac
        uten Ollama fikk «… ikke ferdig» ved hver start."""
        assert "ki_last" not in SH.read_text(encoding="utf-8")

    def test_dokumentene_har_linja_etter_lukk_da_andre_programmer(self):
        """Regel 19 og 8.51 (T4 i gjennomgangen av 8.51): setningen tas inn
        igjen i samme commit som kommandoen kobles inn."""
        setningen = f"Mens den lastes, står «{LINJA_8_51}» i vinduet."
        for tekst in (installasjonen(), HJELP.read_text(encoding="utf-8")):
            assert tekst.count(setningen) == 1
            assert "lukk da andre programmer. " + setningen in tekst


# T1 (gruppens svar 14.12, «velg 1. Egen port»): vinduets ollama serve lytter
# på en egen port, ikke 11434, som Ollama i Docker for kveldsjobben bruker, og
# ikke 8000, som appen bruker. Adressen skrives i OSE_KI_OLLAMA_URL i .env, så
# hentingen finner den. Testene bruker aldri porten selv: prøvebrukerens
# Ollama kan lytte der mens testene går.
EGEN_PORT = 11435
EGEN_URL = f"http://127.0.0.1:{EGEN_PORT}"


def _verten(sti: Path) -> str:
    return sti.read_text(encoding="utf-8", errors="replace").strip()


class TestEgenPort:
    def test_porten_er_ledig_for_appen_og_kveldsjobben(self):
        """Ville feilet hvis vinduets standard fortsatt var 11434, eller
        porten var appens, eller lå der Windows deler ut midlertidige porter
        (49152 og over), eller hvis kveldsjobben og hentingen ikke lenger
        brukte 11434 for Ollama i Docker."""
        import ki_lokal

        tekst = "\n".join(_kode(KI))
        assert f"$KiStandardUrl = '{EGEN_URL}'" in tekst and "11434" not in tekst
        assert EGEN_PORT not in (8000, 11434) and EGEN_PORT < 49152
        assert ki_lokal.STANDARD_URL == "http://127.0.0.1:11434"
        kveld = (START / "kveldshenting.ps1").read_text(encoding="utf-8-sig")
        assert "$OllamaUrl = 'http://127.0.0.1:11434'" in kveld and "11435" not in kveld

    def test_start_ps1_leser_env_paa_nytt_foer_noekkelen_lagres(self):
        """Ville feilet hvis nøkkelen ble skrevet med linjene fra før
        Ki-Forbered, så adressen Ki-Forbered skrev i .env, ble borte."""
        kode = _kode(PS1)
        les = "$linjer = @(Get-Content -LiteralPath '.env' -Encoding UTF8)"
        forbered = kode.index("$ki = Ki-Forbered (Split-Path -Parent $PSScriptRoot)")
        nye = kode.index(
            "$nye = @($linjer | Where-Object { $_ -notmatch '^EODHD_API_KEY=' }) + \"EODHD_API_KEY=$noekkel\""
        )
        plassene = [i for i, l in enumerate(kode) if l == les]
        assert len(plassene) == 2 and plassene[0] < forbered < plassene[1] < nye, plassene

    @WINDOWS
    def test_standarden_er_den_egne_porten(self):
        """Ville feilet hvis vinduet brukte 11434 når verken miljøet eller
        .env har en adresse, så en Ollama hos en annen Windows-bruker eller i
        Docker fikk vinduet til å hoppe over installasjonen."""
        ut = _ps(
            f". '{KI}'; Write-Host (Ki-OllamaUrl @())", {"OSE_START_OLLAMA_URL": None, "OSE_KI_OLLAMA_URL": None}, ""
        )
        assert ut.stdout.strip() == EGEN_URL, ut.stdout + ut.stderr

    @WINDOWS
    def test_miljoeet_og_env_gaar_foran(self):
        """Ville feilet hvis en adresse brukeren har satt i .env eller i
        miljøet, ble overstyrt av den egne porten."""
        linjer = "@('OSE_KI_OLLAMA_URL=http://127.0.0.1:11434')"
        ut = _ps(
            f". '{KI}'; Write-Host (Ki-OllamaUrl {linjer})",
            {"OSE_START_OLLAMA_URL": None, "OSE_KI_OLLAMA_URL": None},
            "",
        )
        assert ut.stdout.strip() == "http://127.0.0.1:11434", ut.stdout + ut.stderr
        ut = _ps(
            f". '{KI}'; Write-Host (Ki-OllamaUrl {linjer})",
            {"OSE_START_OLLAMA_URL": None, "OSE_KI_OLLAMA_URL": "http://127.0.0.1:1234"},
            "",
        )
        assert ut.stdout.strip() == "http://127.0.0.1:1234", ut.stdout + ut.stderr

    @WINDOWS
    def test_serve_lytter_paa_porten_i_adressen_som_skrives_i_env(self, tmp_path, ollama, zipen):
        """Porten og adressen henger sammen. Ville feilet hvis ollama serve
        fra zip-fila lyttet på en annen port enn adressen vinduet spør, fikk
        OLLAMA_HOST fra brukerens miljø, eller adressen ikke ble skrevet i
        .env, så hentingen spurte 11434."""
        from dotenv import dotenv_values

        klasse, url = ollama
        _, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        vert = tmp_path / "serve.vert"
        ut, rot, kall = _tilby(
            tmp_path, url, zip_url, merke=str(klasse.merke), vert=str(vert), ollama_host="0.0.0.0:11434"
        )
        assert kall == ["ollama serve"] and "Gemma er hentet." in ut.stdout, ut.stdout + ut.stderr
        assert _verten(vert) == f"127.0.0.1:{url.rsplit(':', 1)[1]}"
        assert dotenv_values(rot / ".env")["OSE_KI_OLLAMA_URL"] == url

    @WINDOWS
    def test_ollama_fra_foer_startes_paa_porten_fra_env(self, tmp_path, ollama, zipen):
        """Neste start, etter at prøvebrukeren har logget av: adressen står i
        .env. Ville feilet hvis ollama serve ble startet på en annen port enn
        den i .env, eller .env ble endret."""
        klasse, url = ollama
        zip_klasse, zip_url = zipen
        klasse.merke = tmp_path / "serve.merke"
        klasse.modeller = ["gemma4:e4b"]
        vert = tmp_path / "serve.vert"
        rot = tmp_path / "rot"
        rot.mkdir()
        foer = f"OSE_KI_TJENESTE=lokal\r\nOSE_KI_OLLAMA_URL={url}\r\n".encode()
        (rot / ".env").write_bytes(foer)
        ut, _, kall = _tilby(tmp_path, None, zip_url, ollama_finnes=True, merke=str(klasse.merke), vert=str(vert))
        assert _linjene(ut) == ["Starter Ollama i bakgrunnen …", "appen starter"], ut.stdout + ut.stderr
        assert kall == ["ollama serve"] and zip_klasse.kall == []
        assert _verten(vert) == f"127.0.0.1:{url.rsplit(':', 1)[1]}"
        assert (rot / ".env").read_bytes() == foer

    @WINDOWS
    def test_env_beholder_linjene_og_faar_adressen_en_gang(self, tmp_path, ollama, zipen):
        """Ville feilet hvis de andre linjene i .env ble borte, kommentaren
        om adressen ble endret, eller en tom OSE_KI_OLLAMA_URL= ble stående
        foran den nye."""
        from dotenv import dotenv_values

        klasse, url = ollama
        _, zip_url = zipen
        klasse.modeller = ["gemma4:e4b"]
        rot = tmp_path / "rot"
        rot.mkdir()
        (rot / ".env").write_bytes(
            b"EODHD_API_KEY=\r\nOSE_KI_TJENESTE=lokal\r\n# OSE_KI_OLLAMA_URL=http://127.0.0.1:11434\r\nOSE_KI_OLLAMA_URL=\r\n"
        )
        ut, _, _ = _tilby(tmp_path, url, zip_url)
        assert _linjene(ut) == ["appen starter"], ut.stdout + ut.stderr
        assert (rot / ".env").read_text(encoding="utf-8").splitlines() == [
            "EODHD_API_KEY=",
            "OSE_KI_TJENESTE=lokal",
            "# OSE_KI_OLLAMA_URL=http://127.0.0.1:11434",
            f"OSE_KI_OLLAMA_URL={url}",
        ]
        assert dotenv_values(rot / ".env")["OSE_KI_OLLAMA_URL"] == url
        assert not (rot / ".env").read_bytes().startswith(b"\xef\xbb\xbf")

    @WINDOWS
    @pytest.mark.parametrize("hvorfor", ["ci", "annen_tjeneste", "nei_fra_foer"])
    def test_env_roeres_ikke_naar_gemma_ikke_er_aktuelt(self, tmp_path, ollama, zipen, hvorfor):
        """Ville feilet hvis vinduet skrev adressen i .env i CI, med en annen
        tjeneste, eller etter et «ikke nå» fra før."""
        _, url = ollama
        _, zip_url = zipen
        rot = tmp_path / "rot"
        (rot / "data").mkdir(parents=True)
        if hvorfor == "nei_fra_foer":
            (rot / "data" / "ki-nei-ekte").write_text("nei", encoding="utf-8")
        (rot / ".env").write_bytes(b"OSE_KI_TJENESTE=lokal\r\n")
        valg = {"ci": {"ja": "1"}, "annen_tjeneste": {"tjeneste": "gemini"}, "nei_fra_foer": {}}[hvorfor]
        ut, _, _ = _tilby(tmp_path, url, zip_url, **valg)
        assert _linjene(ut) == ["appen starter"], ut.stdout + ut.stderr
        assert (rot / ".env").read_bytes() == b"OSE_KI_TJENESTE=lokal\r\n"

    def test_installasjonen_sier_den_egne_porten(self):
        """Regel 19. Ville feilet hvis installasjonen ikke sa at Ollama fra
        vinduet lytter på sin egen port, og at adressen står i .env."""
        tekst = installasjonen()
        assert f"`OSE_KI_OLLAMA_URL={EGEN_URL}`" in tekst
        assert "kveldsjobben" in tekst.split(f"`OSE_KI_OLLAMA_URL={EGEN_URL}`", 1)[1][:400]


class TestDokumentene:
    """AK15: README-en, installasjonen og hjelpen sier det samme som vinduet."""

    def test_readme_har_setningen_om_mac_ordrett(self):
        """Svaret kl. 00:28. Ville feilet hvis setningen manglet eller var
        endret. Lenken rundt «API-nøkler» teller ikke.

        Story 9.35 (gruppens tekst 14.12 kl. 14:05–15:10, del 2, `bcc2f20f`):
        linja «Ekte kurser:» med setningen fra 00:28 er erstattet av «Kom i
        gang» med gruppens tekst, og Mac står i siste setning under «KI-teksten»,
        ordrett. Ville feilet hvis den setningen manglet, var endret eller sto
        to ganger, eller setningen fra 00:28 sto igjen.

        Gruppens svar 16.12 kl. 23:38: avsnittet om å bytte til en KI-tjeneste
        står sist under «KI-teksten», rett etter Mac-setningen. Ville feilet
        hvis avsnittet ikke sto sist, eller Mac-setningen ikke sto rett før."""
        readme = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", README.read_text(encoding="utf-8"))
        assert readme.count(MAC_SETNINGEN) == 0
        mac = "På Mac kan appen brukes uten KI-tekst eller med egen API-nøkkel til en KI-tjeneste."
        assert readme.count(mac) == 1
        bytte = "**Bytte til en KI-tjeneste etter installasjonen:** installasjonen velger Gemma."
        ki = readme.split("\n### KI-teksten\n", 1)[1].split("\n### ", 1)[0]
        foer, siste = ki.rstrip("\n").removesuffix('\n\n<a name="api-noekler"></a>').rsplit("\n\n", 1)
        assert siste.startswith(bytte), ki[-400:]
        assert foer.endswith("\n\n" + mac), ki[-400:]

    def test_ingen_spoersmaal_eller_frist_i_dokumentene(self):
        """Ville feilet hvis et dokument fortsatt sa at vinduet spør om uv,
        snarveien eller KI-teksten, at man svarer j, eller at det venter i 30
        sekunder."""
        for navn, tekst in (
            ("README", README.read_text(encoding="utf-8")),
            ("installasjonen", installasjonen()),
            ("hjelpen", HJELP.read_text(encoding="utf-8")),
        ):
            for borte in (
                "**Svar `j`**",
                "Skriv `j` og trykk Enter",
                "spør vinduet om det skal installeres",
                "spør vinduet første gang om det skal lage",
                "spør vinduet også om det skal lage",
                "tilbyr å hente",
                "tilbyr den også å hente",
                "Feiler «Hent Gemma»",
                "Vinduet spør om KI-teksten første gang.",
                "Vinduet venter høyst 30 sekunder",
                "Svarer du ikke på 30 sekunder",
                "1, hent Gemma",
                "vinduet viser tre steg",
            ):
                assert borte not in tekst, (navn, borte)

    def test_hjelpen_sier_at_neste_start_proever_igjen(self):
        """Ville feilet hvis hjelpen ikke sa hva som skjer når Gemma ikke blir
        hentet, eller at det er lenken etter nettleseren."""
        hjelp = HJELP.read_text(encoding="utf-8")
        svaret = hjelp.split("### KI-teksten kommer ikke etter første start.\n", 1)[1].split("\n### ", 1)[0]
        assert "Neste start prøver igjen." in svaret and "ledig plass" in svaret and "På Mac" in svaret
        nettleseren = hjelp.split("### Nettleseren åpnes ikke.\n", 1)[1].split("\n### ", 1)[0]
        assert f"«{LENKEN}»" in nettleseren and "ose-signal.localhost:8000" in nettleseren
        # Svaret 14.12 kl. 01:22: linja i det gamle konsollvinduet, ordrett.
        assert f"«{GAMLE_VINDUET}»" in nettleseren

    def test_installasjonen_sier_zip_fila_plassen_og_lenken(self):
        """Ville feilet hvis installasjonen ikke sa hvor Ollama legges, hvor
        mye plass som trengs, at neste start prøver igjen, eller hvilken
        adresse nettleseren åpner."""
        tekst = installasjonen()
        assert "`%LOCALAPPDATA%\\OSE Signal\\Ollama`" in tekst
        assert "15,3 GB" in tekst and "9,5 GB" in tekst and "neste start prøver igjen" in tekst
        assert "http://ose-signal.localhost:8000" in tekst and f"«{LENKEN}»" in tekst
        assert f"«{GAMLE_VINDUET}»" in tekst


def test_ci_kjoerer_testene_for_8_47_paa_windows():
    """AK16. Ville feilet hvis CI ikke kjørte testene for 8.47 på Windows,
    eller godtok at de ble hoppet over."""
    ci = CI.read_text(encoding="utf-8")
    steget = ci.split("- name: Installasjonen uten hjelp på Windows (8.47)\n", 1)[1].split("\n      - name:", 1)[0]
    assert "if: runner.os == 'Windows'" in steget
    assert "uv run pytest -q -p no:cacheprovider -rs tests/test_installasjonen_uten_hjelp_8_47.py" in steget
    assert 'if grep -q "skipped" "$RUNNER_TEMP/uten-hjelp.log"; then' in steget and "exit 1" in steget
