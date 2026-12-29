# Story 3.5a: start med dobbeltklikk med uv, uten Docker (gruppens svar
# 23.10 kl. 16:16 og 16:37). Startes av «Start demoen.cmd» og «Start den
# ekte versjonen.cmd» i rota. Fila er UTF-8 med BOM, fordi Windows
# PowerShell 5.1 ellers leser æ, ø og å feil.
#
# Webserveren startes med waitress bare på 127.0.0.1:8000, aldri med debug,
# og aldri med src/app.py som skript, som var med debug=True til 8.20c
# (U76) og bruker Flasks egen server. Nøkkelen vises
# aldri og skrives bare til .env.
#
# Story 8.47 (gruppens svar 13.12 kl. 21:55 og 14.12 kl. 00:12): vinduet
# spør ikke om noe, utenom nøkkelen fra EODHD første gang, og venter bare på
# Enter etter en feil. Nettleseren åpnes på http://ose-signal.localhost:8000,
# og ingen linje viser 127.0.0.1, som webserveren lytter på.
#
# OSE_START_SVAR_JA=1 venter ikke på Enter (CI). OSE_START_UTEN_NETTLESER=1
# åpner ingen nettleser (CI). OSE_START_UTEN_INSTALLASJON=1 installerer
# verken uv, Ollama eller Gemma (testene).

param(
    [ValidateSet('demo', 'ekte')]
    [string]$Versjon = 'demo'
)

$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { }
# Forprøven 24.10 (funn 4): Python skriver æ, ø og å som UTF-8, også når
# utskriften går til en fil, som i CI.
$env:PYTHONIOENCODING = 'utf-8'

# Story 8.47: adressen brukeren ser. Nettlesere sender *.localhost til
# maskinen selv. Skriptet spør appen på 127.0.0.1, som webserveren lytter på.
$Adresse = 'http://ose-signal.localhost:8000'
$Lokal = 'http://127.0.0.1:8000'
# Story 8.47 (tillegget 14.12 kl. 01:44): tiden første gang, fra nøkkelen er
# limt inn til appen er åpen i nettleseren. Gruppens svar 14.12 kl. 18:35:
# ca. 8 minutter (7 målt i installasjonstesten på Windows med Gemma, pluss ca.
# 1 minutt for hentingen av kursene). Ikke målt på Mac.
$FoersteGangTid = 'ca. 8 minutter'
$SvarJa = $env:OSE_START_SVAR_JA -eq '1'
# Story 2.28 del 3 (svar 4b, gruppens melding 27.12 kl. 20:24): koden hentingen gir
# når en annen henting kjører, KODE_EN_ANNEN_HENTER i src/hentelaas.py.
$KodeEnAnnenHenter = 7
# Story 8.57 (C3, gruppens svar 28.12 kl. 12:22): KODE_BARE_INDEKSEN og
# KODE_BARE_TATT_INN i src/fetch_prices.py. Kursene er hentet: bare hovedindeksen
# mangler, eller bare en aksje som ble fulgt etter kveldens henting.
$KodeBareIndeksen = 3
$KodeBareTattInn = 4
# Story 2.28 del 3 (C5): datoen vinduet sist så etter kvelden.
$KveldSjekket = ''
$server = $null
# 3.5e: den andre versjonen fra mappa kjører fortsatt mens uv sync går.
$AndreVersjon = $false

function Vent-PaaEnter {
    if (-not $SvarJa) { [void](Read-Host 'Trykk Enter for å lukke vinduet') }
}

function Stopp-Serveren {
    # Gjennomgangen (BH3, ECH2): uv, python og waitress i samme tre.
    if ($script:server -and -not $script:server.HasExited) {
        try { & taskkill.exe /T /F /PID $script:server.Id | Out-Null } catch { }
    }
}

function Stopp([string]$Melding) {
    Stopp-Serveren
    Write-Host ''
    Write-Host "Noe gikk galt: $Melding"
    Write-Host 'Står det fortsatt fast, er det mer hjelp under «Start med dobbeltklikk» i docs/hjelp.md i mappa.'
    Vent-PaaEnter
    exit 1
}

# Gjennomgangen (BH4, VG2): også en feil skriptet ikke har ventet, gir
# beskjeden på norsk, og vinduet står til Enter.
# Gjennomgangen av 3.5d (BH13): punktum etter meldingen, også når den mangler.
trap { $m = "$($_.Exception.Message)".Trim().TrimEnd('.'); Stopp "en feil skriptet ikke ventet: $m. Lukk vinduet og dobbeltklikk på nytt." }

function Opptatt {
    # Svarer noe på porten, uansett hva (gjennomgangen, BH16 og ECH7).
    $klient = New-Object System.Net.Sockets.TcpClient
    try {
        $klient.Connect('127.0.0.1', 8000)
        return $true
    } catch {
        return $false
    } finally {
        $klient.Close()
    }
}

# Forprøven 24.10 (funn 7, gruppens svar kl. 12:04): den andre versjonen av
# OSE Signal kjennes på kommandolinja fra skriptene, med waitress-serve,
# --listen=127.0.0.1:8000 og app:app. Alt annet stoppes aldri.
function Er-OseSignal([string]$Kommandolinje) {
    if (-not $Kommandolinje) { return $false }
    # Gjennomgangen av 3.5d (BH3, ECH2): bare waitress-serve fra .venv i denne
    # mappa, så en annen app med app:app på porten aldri stoppes.
    $venv = [regex]::Escape((Join-Path (Get-Location).ProviderPath '.venv\Scripts\waitress-serve'))
    return ($Kommandolinje -match ('(^|[\s"''])' + $venv + '(\.exe)?["'']?(\s|$)')) -and
        ($Kommandolinje -match '(^|\s)--listen=127\.0\.0\.1:8000(\s|$)') -and
        ($Kommandolinje -match '(^|\s)app:app(\s|$)')
}

# Gruppens svar 07.11 kl. 11:47: etter Windows-oppdateringen 29.10 melder
# Windows tilstanden til en lytter feil av og til, også i netstat, og ofte
# mangler raden der. Her kjennes lytteren på lokal port 8000 og fjernadressen
# 0.0.0.0:0 eller [::]:0, uansett tilstand. netstat startes gjennom .NET med
# full sti, fordi PowerShell ikke kjører en .exe når PATHEXT mangler.
function Netstat-Lyttere {
    $linjer = @()
    try {
        $start = New-Object System.Diagnostics.ProcessStartInfo((Join-Path $env:SystemRoot 'System32\NETSTAT.EXE'), '-ano')
        $start.RedirectStandardOutput = $true
        $start.UseShellExecute = $false
        $start.CreateNoWindow = $true
        $netstat = [System.Diagnostics.Process]::Start($start)
        # Gjennomgangen (BH4, ECH7): høyst 5 sekunder, så et netstat som
        # henger, ikke holder vinduet. Da stoppes bare netstat, som skriptet
        # startet selv.
        $tekst = $netstat.StandardOutput.ReadToEndAsync()
        if ($netstat.WaitForExit(5000) -and $tekst.Wait(5000)) {
            $linjer = @($tekst.Result -split "`r?`n")
        } else {
            try { $netstat.Kill() } catch { }
        }
    } catch { }
    Lyttere-I-Netstat $linjer
}

function Lyttere-I-Netstat([string[]]$Linjer) {
    # Prosessene i linjene fra netstat -ano med lokal port 8000 og
    # fjernadressen 0.0.0.0:0 eller [::]:0. Tilstanden leses ikke.
    $ider = foreach ($linje in $Linjer) {
        $deler = @("$linje".Trim() -split '\s+')
        if ($deler.Count -ge 4 -and $deler[0] -eq 'TCP' -and $deler[1] -match ':8000$' -and
            $deler[2] -match '^(0\.0\.0\.0|\[::\]):0$' -and $deler[-1] -match '^[1-9]\d*$') {
            [int]$deler[-1]
        }
    }
    @($ider | Select-Object -Unique)
}

function Lyttere {
    # Prosessene som lytter på port 8000, med navn og kommandolinje.
    $ider = @()
    try {
        $ider = @(Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction Stop | Select-Object -ExpandProperty OwningProcess -Unique)
    } catch { }
    # Svaret 07.11 kl. 11:47: ser ikke Get-NetTCPConnection lytteren, spør
    # netstat, opptil fem ganger med et halvt sekund imellom. Før netstat
    # spørres Get-NetTCPConnection uten tilstand, etter raden med fjernport 0:
    # 30 av 30 ganger 07.11, mot 0 og 4 av 30 for netstat (spørsmål 3 i
    # spesifikasjonen for 2.16). Raden uten tilstand tas med også når en
    # annen lytter er sett, så en lytter med feil tilstand ved siden av den
    # ikke blir borte (gjennomgangen, BH2).
    for ($i = 0; $i -lt 5; $i++) {
        if ($i -gt 0) { Start-Sleep -Milliseconds 500 }
        $flere = @()
        try {
            $flere = @(Get-NetTCPConnection -LocalPort 8000 -ErrorAction Stop |
                Where-Object { $_.RemotePort -eq 0 -and $_.RemoteAddress -in @([System.Net.IPAddress]::Any.ToString(), [System.Net.IPAddress]::IPv6Any.ToString()) -and $_.OwningProcess -gt 0 } |
                Select-Object -ExpandProperty OwningProcess)
        } catch { }
        if ($ider.Count -eq 0 -and $flere.Count -eq 0) { $flere = @(Netstat-Lyttere) }
        $ider = @($ider + $flere | Select-Object -Unique)
        if ($ider.Count -gt 0) { break }
    }
    foreach ($id in $ider) {
        $prosess = $null
        try { $prosess = Get-CimInstance Win32_Process -Filter "ProcessId=$id" -ErrorAction Stop } catch { }
        if ($prosess) {
            $navn = $prosess.Name
            # Gjennomgangen av 3.5d (BH14, ECH3): en prosess startet som
            # administrator eller av en annen bruker gir ingen kommandolinje.
            if (-not $prosess.CommandLine) { $navn += ', som skriptet ikke kunne lese kommandolinja til (kanskje startet som administrator)' }
            [pscustomobject]@{ Id = $id; Navn = $navn; Kommandolinje = $prosess.CommandLine }
        } else {
            [pscustomobject]@{ Id = $id; Navn = 'ukjent'; Kommandolinje = '' }
        }
    }
}

# Gruppens svar 24.10 kl. 20:00 (3.5e): før uv sjekkes porten, og et annet
# program stopper skriptet der. Den andre versjonen fra mappa stoppes først
# rett før webserveren, med -Stopp $true, så den kjører videre hvis skriptet stopper før det, for eksempel fordi uv eller
# uv sync feiler. Feiler hentingen, starter appen likevel, og da stoppes den.
function Frigjoer-Porten([bool]$Stopp) {
    if (-not (Opptatt)) { return }
    $lyttere = @(Lyttere)
    # Gjennomgangen av 3.5d (ECH4): lytteren stoppet av seg selv i mellomtiden.
    if ($lyttere.Count -eq 0 -and -not (Opptatt)) { return }
    $fremmede = @($lyttere | Where-Object { -not (Er-OseSignal $_.Kommandolinje) })
    if ($lyttere.Count -eq 0 -or $fremmede.Count -gt 0) {
        if ($fremmede.Count -gt 0) {
            $hvem = ($fremmede | ForEach-Object { "$($_.Navn) (prosess $($_.Id))" }) -join ', '
        } else {
            $hvem = 'et program skriptet ikke fant navnet på'
        }
        Stopp "et annet program svarer allerede på porten, og det er ikke OSE Signal fra denne mappa. Programmet er $hvem. Skriptet stopper aldri andre programmer. Er det demoen eller appen i Docker, stopper du den med docker compose --profile demo down i et terminalvindu i mappa med koden. Ellers lukker du programmet. Dobbeltklikk så på nytt."
    }
    if (-not $Stopp) {
        $ider = ($lyttere | ForEach-Object { $_.Id }) -join ', '
        Write-Host "Den andre versjonen av OSE Signal kjører allerede (prosess $ider). Den stoppes rett før denne starter appen, så den kjører videre hvis skriptet stopper før det."
        $script:AndreVersjon = $true
        return
    }
    foreach ($lytter in $lyttere) {
        Write-Host "Den andre versjonen av OSE Signal (prosess $($lytter.Id)) stoppes nå, så denne kan starte."
        # Bare lytteren, python.exe; uv og waitress-serve.exe over den stopper
        # når den stopper (gjennomgangen av 3.5d, BH8).
        try { Stop-Process -Id $lytter.Id -Force -ErrorAction Stop } catch { }
    }
    for ($i = 0; $i -lt 30 -and (Opptatt); $i++) { Start-Sleep -Seconds 1 }
    if (Opptatt) {
        Stopp "porten ble ikke ledig etter 30 sekunder. Lukk vinduet der den andre versjonen kjører, og dobbeltklikk på nytt."
    }
    Write-Host 'Den andre versjonen er stoppet, og porten er ledig.'
}

function Svarer([string]$Url) {
    try {
        $svar = Invoke-WebRequest -Uri $Url -UseBasicParsing -TimeoutSec 2
        return $svar.StatusCode -eq 200
    } catch {
        return $false
    }
}

# Til mappa skriptet ligger i, uansett hvor det ble startet fra.
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)

# Story 8.47 (gruppens svar 14.12 kl. 01:47): vinduet viser korte linjer med
# vanlige ord. Det tekniske fra uv sync, demoen og hentingen (antall kall,
# kvoter, AD-7, filnavn) går til loggfila, og webserveren skriver til sin
# egen. Feiler noe, sier vinduet det med én linje og stien til loggfila.
$Logg = Join-Path (Get-Location).ProviderPath 'data\start.log'
$LoggWeb = Join-Path (Get-Location).ProviderPath 'data\webserver.log'

function Ny-Datamappe {
    $mappe = Split-Path -Parent $script:Logg
    if (-not (Test-Path -LiteralPath $mappe)) { $null = New-Item -ItemType Directory -Path $mappe }
}

function Les-Delt([string]$Fil) {
    # Et program som startet et annet og lot det stå, kan holde fila åpen.
    $strom = [IO.File]::Open($Fil, 'Open', 'Read', 'ReadWrite')
    try { (New-Object IO.StreamReader($strom, [Text.Encoding]::UTF8)).ReadToEnd() } finally { $strom.Dispose() }
}

# Kjører kommandoen med utskriften i loggfila, og viser bare «‹tekst› …
# ferdig» eller «… feilet». Gir koden kommandoen gikk ut med.
function Kjoer-Steg([string]$Tekst, [string]$Kommando) {
    Write-Host "$Tekst … " -NoNewline
    Ny-Datamappe
    $deler = $Kommando -split ' '
    $ut = [IO.Path]::GetTempFileName()
    $feil = [IO.Path]::GetTempFileName()
    try {
        $prosess = Start-Process -FilePath $deler[0] -ArgumentList $deler[1..($deler.Count - 1)] -NoNewWindow -PassThru -RedirectStandardOutput $ut -RedirectStandardError $feil
        # Uten Handle gir Windows PowerShell 5.1 ingen ExitCode etterpå.
        $null = $prosess.Handle
        $prosess.WaitForExit()
        $kode = $prosess.ExitCode
        $hode = "=== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $($Tekst): $Kommando (kode $kode) ==="
        $innhold = $hode + "`r`n" + (Les-Delt $ut) + (Les-Delt $feil) + "`r`n"
        [IO.File]::AppendAllText($script:Logg, $innhold, (New-Object Text.UTF8Encoding($false)))
    } finally {
        Remove-Item -LiteralPath $ut, $feil -ErrorAction SilentlyContinue
    }
    # Story 2.28 del 3 (BL1, svaret 27.12 kl. 22:47): kode 7 er ingen feil.
    # Story 8.57 (C3): heller ikke 3 og 4, som bare hentingen gir.
    $hentingen = $Kommando.EndsWith('/fetch_prices.py')
    if ($kode -eq 0 -or ($hentingen -and $kode -eq $KodeBareTattInn)) { Write-Host 'ferdig' }
    elseif ($hentingen -and $kode -eq $KodeBareIndeksen) { Write-Host 'ferdig, men hovedindeksen mangler' }
    elseif ($kode -eq $KodeEnAnnenHenter) { Write-Host 'stoppet: en annen henting kjører' } else { Write-Host 'feilet' }
    return $kode
}

# Story 8.47, T2 (gruppens svar 14.12, «Sjekk med /api/user»): nøkkelen
# sjekkes med /api/user, som er gratis, gjennom hent_kvote i fetch_prices.py
# (AD-2), før den lagres. Nøkkelen gis bare til miljøet for den ene
# kommandoen, aldri på kommandolinja, og miljøet i vinduet leses og endres
# ikke (M2). Utskriften går til loggfila, og vinduet viser ingenting. Gir 0
# (godtatt), 5 (avvist med 401 eller 403) eller en annen kode (kunne ikke
# sjekkes, for eksempel uten nett eller uten uv).
function Sjekk-Noekkel([string]$Noekkel) {
    Ny-Datamappe
    $kommando = 'uv run python src/sjekk_noekkel.py'
    try {
        $start = New-Object Diagnostics.ProcessStartInfo
        $start.FileName = (Get-Command 'uv' -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
        $start.Arguments = 'run python src/sjekk_noekkel.py'
        $start.WorkingDirectory = (Get-Location).Path
        $start.UseShellExecute = $false
        $start.CreateNoWindow = $true
        $start.RedirectStandardOutput = $true
        $start.RedirectStandardError = $true
        $start.StandardOutputEncoding = New-Object Text.UTF8Encoding($false)
        $start.StandardErrorEncoding = New-Object Text.UTF8Encoding($false)
        $start.EnvironmentVariables['PYTHONIOENCODING'] = 'utf-8'
        $start.EnvironmentVariables['EODHD_API_KEY'] = $Noekkel
        $prosess = [Diagnostics.Process]::Start($start)
        $feil = $prosess.StandardError.ReadToEndAsync()
        $ut = $prosess.StandardOutput.ReadToEnd()
        $prosess.WaitForExit()
        $kode = $prosess.ExitCode
        $tekst = $ut + $feil.Result
    } catch {
        $kode = 6
        $tekst = "$($_.Exception.GetType().Name)`r`n"
    }
    $hode = "=== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') Sjekker nøkkelen hos EODHD: $kommando (kode $kode) ==="
    [IO.File]::AppendAllText($script:Logg, $hode + "`r`n" + $tekst + "`r`n", (New-Object Text.UTF8Encoding($false)))
    return $kode
}

if ($Versjon -eq 'demo') {
    Write-Host 'OSE Signal: demoen, med oppdiktede selskaper og kurser.'
} else {
    Write-Host 'OSE Signal: den ekte versjonen, med kurser fra EODHD.'
}
Write-Host 'Vinduet må være åpent mens appen kjører. Stopp appen ved å lukke vinduet, eller med Ctrl+C.'
Write-Host ''

# Gruppens svar 23.10 kl. 23:31 (b): i en mappe med .git, en klon, stopper
# den ekte versjonen før uv, .env og hentingen, også på main, så et
# dobbeltklikk i en klon aldri henter med gruppens nøkkel. En ZIP-fil har
# ingen .git. Erstatter vernet «bare fra main» (VG1 og ECH9).
if ($Versjon -eq 'ekte' -and (Test-Path -LiteralPath '.git')) {
    Stopp 'mappa har .git (en klon av repoet eller et eget git-repo), og der starter ikke den ekte versjonen. Last ned en egen kopi med «Download ZIP» på GitHub, pakk den ut, og bruk din egen nøkkel fra EODHD. Demoen kan startes herfra.'
}

# Porten før uv og hentingen (forprøven 24.10, funn 7): et annet program
# stopper skriptet her. Den andre versjonen stoppes rett før webserveren (3.5e).
Frigjoer-Porten $false

# uv: på PATH, i .local\bin i brukermappa, eller installert nå, uten
# spørsmål (story 8.47).
$uvMappe = Join-Path $env:USERPROFILE '.local\bin'
if (-not (Get-Command uv -ErrorAction SilentlyContinue) -and (Test-Path -LiteralPath (Join-Path $uvMappe 'uv.exe'))) {
    $env:Path = "$uvMappe;$env:Path"
}
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host 'Appen trenger uv, som installerer Python og pakkene appen bruker.'
    if ($env:OSE_START_UTEN_INSTALLASJON -eq '1') {
        Stopp 'uv er ikke installert, og OSE_START_UTEN_INSTALLASJON=1 lar ikke vinduet installere den.'
    }
    Write-Host 'uv er ikke installert, så den installeres nå med den offisielle installasjonen fra astral.sh, i brukermappa di.'
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    if ($LASTEXITCODE -ne 0) { Stopp "installasjonen av uv feilet (kode $LASTEXITCODE). Sjekk at maskinen er koblet til nettet, og dobbeltklikk på nytt." }
    $env:Path = "$uvMappe;$env:Path"
    if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
        Stopp 'uv ble ikke funnet etter installasjonen. Lukk vinduet og dobbeltklikk på nytt.'
    }
}

$kode = Kjoer-Steg 'Installerer appen' 'uv sync'
if ($kode -ne 0) {
    # Gjennomgangen av 3.5e (BH, ECH): på Windows kan uv sync feile fordi
    # den andre versjonen holder filer i .venv åpne, og da er nettet feil grunn.
    if ($AndreVersjon) { Stopp "Installasjonen av appen feilet, fordi den andre versjonen av OSE Signal kjører fra denne mappa. Lukk vinduet der den kjører, og dobbeltklikk på nytt. Loggfila: $Logg" }
    Stopp "Installasjonen av appen feilet. Sjekk at maskinen er koblet til nettet, og dobbeltklikk på nytt. Loggfila: $Logg"
}

if ($Versjon -eq 'demo') {
    $kode = Kjoer-Steg 'Lager demodataene' 'uv run python src/demo.py'
    if ($kode -ne 0) { Stopp "Demodataene kunne ikke lages. Lukk andre vinduer der demoen kjører, og dobbeltklikk på nytt. Loggfila: $Logg" }
    $env:OSE_DEMO = '1'
} else {
    Remove-Item Env:OSE_DEMO -ErrorAction SilentlyContinue
    if (-not (Test-Path -LiteralPath '.env')) { Copy-Item -LiteralPath '.env.example' -Destination '.env' }
    $linjer = @(Get-Content -LiteralPath '.env' -Encoding UTF8)
    $harNoekkel = @($linjer | Where-Object { $_ -match '^EODHD_API_KEY=\S' }).Count -gt 0
    # Story 8.47 (gruppens svar 14.12 kl. 02:05, spørsmål 12): før boksen
    # avgjøres det om Gemma hentes, så takke-setningen bare nevner Gemma da.
    # Ingenting hentes her; det gjør Ki-Installer etter nøkkelen.
    . (Join-Path $PSScriptRoot 'ki-modell.ps1')
    # T5 i gjennomgangen 14.12: detaljene fra KI-installasjonen går til loggfila.
    $script:KiLogg = $Logg
    $ki = Ki-Forbered (Split-Path -Parent $PSScriptRoot)
    if (-not $harNoekkel) {
        # Story 8.47, tillegget 14.12 kl. 01:44 (rådet anbefalte det): boksen med de
        # tre stegene ordrett før nettleseren åpner EODHD, og spørsmålet rett under.
        # Den erstatter linjene fra svarene kl. 00:12 og 01:08. EODHD sender fra
        # dashbordet til innlogging når man ikke er logget inn (sjekket 14.12), så
        # dashbordet åpnes direkte.
        # Gruppens svar 14.12 kl. 18:35 (installasjonstesten, rådet anbefalte det):
        # forklaringen står først, så linja om pausen, og nettleseren åpnes
        # etter 15 sekunder, så vinduet kan leses før eodhd.com kommer foran.
        $PauseFoerEodhd = 15
        $strek = '=' * 72
        Write-Host ''
        Write-Host $strek -ForegroundColor Yellow
        Write-Host '1. Lag en gratis konto, eller logg inn.' -ForegroundColor Yellow
        Write-Host '2. Kopier «API token» med kopiknappen på https://eodhd.com/cp/dashboard.' -ForegroundColor Yellow
        Write-Host '3. KOM TILBAKE TIL DETTE VINDUET og lim inn nøkkelen: høyreklikk eller Ctrl+V, og trykk Enter.' -ForegroundColor Yellow
        Write-Host 'Nettleseren åpner eodhd.com om 15 sekunder.' -ForegroundColor Yellow
        Write-Host $strek -ForegroundColor Yellow
        if ($env:OSE_START_UTEN_NETTLESER -ne '1') { Start-Sleep -Seconds $PauseFoerEodhd; Start-Process 'https://eodhd.com/cp/dashboard' }
        # T2 i gjennomgangen 14.12 (gruppens svar 14.12): avviser EODHD
        # nøkkelen med 401 eller 403, spør vinduet igjen uten å lagre. Kan den
        # ikke sjekkes, lagres den som før, og vinduet sier det kort, så ingen
        # låses ute uten nett.
        while ($true) {
            # Read-Host legger til «: », og -AsSecureString viser stjerner.
            $sikker = Read-Host 'Lim inn nøkkelen her og trykk Enter' -AsSecureString
            $peker = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($sikker)
            try {
                # Uten mellomrom og linjeskift, som i start.sh (gjennomgangen, BH7).
                $noekkel = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($peker) -replace '\s', ''
            } finally {
                [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($peker)
            }
            if (-not $noekkel) { Stopp 'ingen nøkkel ble limt inn. Dobbeltklikk på nytt, og lim inn nøkkelen når vinduet spør.' }
            $sjekk = Sjekk-Noekkel $noekkel
            if ($sjekk -ne 5) { break }
            Write-Host 'EODHD godtok ikke nøkkelen. Lim den inn på nytt.'
        }
        if ($sjekk -ne 0) { Write-Host 'Nøkkelen kunne ikke sjekkes hos EODHD nå, så den lagres uten sjekk.' }
        # T1 i gjennomgangen 14.12: Ki-Forbered kan ha skrevet adressen til
        # Ollama i .env etter at linjene over ble lest.
        $linjer = @(Get-Content -LiteralPath '.env' -Encoding UTF8)
        $nye = @($linjer | Where-Object { $_ -notmatch '^EODHD_API_KEY=' }) + "EODHD_API_KEY=$noekkel"
        [IO.File]::WriteAllText((Join-Path (Get-Location) '.env'), (($nye -join "`r`n") + "`r`n"), (New-Object System.Text.UTF8Encoding($false)))
        Remove-Variable noekkel, nye
        # Tillegget kl. 01:44: takke-setningen rett etter at nøkkelen er lagret.
        # Svaret kl. 02:05: Gemma bare når Gemma faktisk installeres.
        if (Ki-HenterGemma $ki) { Write-Host "Takk! Nøkkelen er lagret. Nå installeres språkmodellen Gemma og resten av appen. Første gang tar det $FoersteGangTid. Du trenger ikke gjøre noe. OSE Signal åpnes av seg selv i nettleseren når den er klar." } else { Write-Host "Takk! Nøkkelen er lagret. Nå installeres resten av appen. Første gang tar det $FoersteGangTid. Du trenger ikke gjøre noe. OSE Signal åpnes av seg selv i nettleseren når den er klar." }
    }
    # Story 2.28 del 3 (C5): startes appen kl. 22 eller senere, er hentingen
    # her kveldens, og løkka nederst henter ikke en gang til samme dato.
    $naa = Get-Date
    if ($naa.Hour -ge 22) { $script:KveldSjekket = $naa.ToString('yyyy-MM-dd') }
    # Story 8.47: første gang hentes Ollama og Gemma på Windows, uten
    # spørsmål, etter nøkkelen og før første henting. Bare den ekte versjonen.
    Ki-Installer $ki
    # T9 i gjennomgangen 14.12 og story 8.51 (gruppens svar 14.12 kl. 02:05):
    # ki_last.py laster Gemma før hentingen og skriver «Starter språkmodellen
    # Gemma … (første gang kan det ta noen minutter) … ferdig», så vinduet
    # aldri står stille i minutter uten forklaring. Med en annen tjeneste
    # eller et «ikke nå» skriver den ingenting. Koden stopper ikke appen.
    uv run python src/ki_last.py
    $kode = Kjoer-Steg 'Henter kursene, regner signalet og lager KI-tekst' 'uv run python src/fetch_prices.py'
    if ($kode -eq $KodeEnAnnenHenter) { Write-Host 'En annen henting kjører nå. Appen åpnes med det som er hentet før.' }
    elseif ($kode -notin 0, $KodeBareIndeksen, $KodeBareTattInn) { Write-Host "Kursene ble ikke hentet. Appen åpnes likevel, med det som er hentet før. Loggfila: $Logg" }
}

# 3.5e: den andre versjonen stoppes først nå. Svarer et annet program på
# porten nå, stoppes det ikke, og vinduet sier hva man gjør.
Frigjoer-Porten $true

Write-Host 'Åpner OSE Signal …'
Ny-Datamappe
$env:PYTHONPATH = 'src'
# Story 8.47 (gruppens svar 14.12 kl. 01:08): webserveren skriver ikke
# «Serving on http://127.0.0.1:8000» i vinduet, bare advarsler og feil
# (src/app.py). Docker og start.sh setter den ikke.
$env:OSE_WAITRESS_BARE_FEIL = '1'
# Forprøven 24.10 (funn 6): 8 tråder, så waitress ikke skriver «Task queue depth».
$server = Start-Process -FilePath 'uv' -ArgumentList 'run', 'waitress-serve', '--listen=127.0.0.1:8000', '--threads=8', 'app:app' -NoNewWindow -PassThru -RedirectStandardError $LoggWeb
# Uten Handle gir Windows PowerShell 5.1 ingen ExitCode etterpå.
$null = $server.Handle
$klar = $false
for ($i = 0; $i -lt 120; $i++) {
    if ($server.HasExited) { break }
    if (Svarer $Lokal) { $klar = $true; break }
    Start-Sleep -Seconds 1
}
if (-not $klar) { Stopp "appen svarte ikke etter 2 minutter. Lukk vinduet og dobbeltklikk på nytt. Loggfila: $LoggWeb" }

# Story 2.28 del 3 (C5): sjekken kveldshenting.ps1 bruker, src/dagen_ferdig.py,
# som bare leser basen, uten nøkkel og uten kall. Utskriften går til loggfila,
# og vinduet viser ingenting. Sann bare med kode 0 og nøyaktig én linje som
# begynner med FERDIG og datoen, som i kveldshenting.ps1. Kjoer-Steg endres
# ikke, fordi installasjonstesten kjører den alene.
# Story 8.59 (ECH3, D1): svarer ikke sjekken innen grensen, stoppes den med
# prosessene under, og dagen regnes som ikke ferdig, så hentingen går som ellers.
# Hentingen har ingen grense, fordi den kan ha brukt kall uten å lagre.
function Dagen-Er-Ferdig([int]$Sekunder = 120) {
    Ny-Datamappe
    $ut = [IO.Path]::GetTempFileName()
    $feil = [IO.Path]::GetTempFileName()
    try {
        $prosess = Start-Process -FilePath 'uv' -ArgumentList 'run', '--no-sync', 'python', 'src/dagen_ferdig.py' -NoNewWindow -PassThru -RedirectStandardOutput $ut -RedirectStandardError $feil
        $null = $prosess.Handle
        if ($prosess.WaitForExit($Sekunder * 1000)) {
            $kode = $prosess.ExitCode
            $utfall = "kode $kode"
        } else {
            try { & taskkill.exe /T /F /PID $prosess.Id 2>&1 | Out-Null } catch { }
            $null = $prosess.WaitForExit(5000)
            $kode = -1
            $utfall = "svarte ikke innen $Sekunder sekunder"
        }
        $tekst = Les-Delt $ut
        $hode = "=== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') Kl. 22: sjekker dagen: uv run --no-sync python src/dagen_ferdig.py ($utfall) ==="
        [IO.File]::AppendAllText($script:Logg, $hode + "`r`n" + $tekst + (Les-Delt $feil) + "`r`n", (New-Object Text.UTF8Encoding($false)))
    } finally {
        Remove-Item -LiteralPath $ut, $feil -ErrorAction SilentlyContinue
    }
    $linjer = @(($tekst -split "`r?`n") | Where-Object { $_ -cmatch '^FERDIG \d{4}-\d{2}-\d{2}' })
    return ($kode -eq 0 -and $linjer.Count -eq 1)
}

# Story 2.28 del 3 (C5, AK2, svar 7 ja): fra kl. 22 (TIDSGRENSE i
# src/boersdag.py), én gang per dato mens vinduet står åpent.
function Skal-Se-Etter-Kvelden([datetime]$Naa, [string]$Sjekket) {
    return ($Naa.Hour -ge 22 -and $Sjekket -ne $Naa.ToString('yyyy-MM-dd'))
}

# Story 2.28 del 3 (C4–C6): løkka nederst kaller denne hvert minutt. Datoen
# merkes før sjekken, så en henting som feiler, ikke prøves igjen samme kveld
# (kveldsjobben gjør nye forsøk). En feil her stopper ikke appen.
function Se-Etter-Kvelden {
    $naa = Get-Date
    if (-not (Skal-Se-Etter-Kvelden $naa $script:KveldSjekket)) { return }
    $script:KveldSjekket = $naa.ToString('yyyy-MM-dd')
    try {
        if (Dagen-Er-Ferdig) { return }
        # Story 8.57 (ECH2 i gjennomgangen av 2.28 del 3): --no-sync, fordi webserveren kjører fra .venv nå.
        $kode = Kjoer-Steg 'Kl. 22: henter dagens kurser' 'uv run --no-sync python src/fetch_prices.py'
        if ($kode -in 0, $KodeBareIndeksen, $KodeBareTattInn) { Write-Host 'Last siden på nytt i nettleseren.' }
        elseif ($kode -eq $KodeEnAnnenHenter) { Write-Host 'En annen henting kjører nå. Last siden på nytt i nettleseren når den er ferdig.' }
        else { Write-Host "Dagens kurser ble ikke hentet nå. Loggfila: $Logg" }
    } catch {
        Write-Host "Dagens kurser ble ikke hentet nå. Loggfila: $Logg"
    }
}

Write-Host ''
Write-Host 'Appen kjører.'
Write-Host 'Lukk dette vinduet, eller trykk Ctrl+C, for å stoppe den.'
# Story 3.6 (del C): snarveien på skrivebordet i Windows, første gang.
. (Join-Path $PSScriptRoot 'snarvei.ps1')
# Story 3.7 og 8.47: snarveien først, uten spørsmål, så nettleseren, og så
# lenken «Trykk her for å åpne OSE Signal». Har appen alt stoppet, skjer
# ingenting av det (gjennomgangen av 3.6, ECH2). OSE_START_UTEN_NETTLESER=1
# åpner ingen nettleser (CI).
Snarvei-Og-Nettleser $Versjon (Split-Path -Parent $PSScriptRoot) { -not $server.HasExited } { Start-Process $Adresse } $Adresse
# Story 2.28 del 3 (C4, svar 7 ja): den ekte versjonen ser på klokka hvert
# minutt mens appen kjører, og henter dagens kurser fra kl. 22. Webserveren
# henter aldri selv (AD-10). Demoen venter som før.
if ($Versjon -eq 'ekte') {
    while (-not $server.WaitForExit(60000)) { Se-Etter-Kvelden }
} else {
    $server.WaitForExit()
}
# Gjennomgangen (BH2, VG2): stopper appen av seg selv, står beskjeden.
if ($server.ExitCode -ne 0) { Stopp "appen stoppet med kode $($server.ExitCode). Startet du demoen eller den ekte versjonen i et annet vindu, er det den som kjører nå, og dette vinduet kan lukkes. Ellers står grunnen i loggfila $($LoggWeb): lukk vinduet og dobbeltklikk på nytt." }
