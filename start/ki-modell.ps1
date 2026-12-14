# Story 8.47 (gruppens svar 13.12 kl. 21:55 og 14.12 kl. 00:12, 00:13 og
# 00:28, spec-8-47-installasjonen-uten-hjelp.md): første gang den ekte
# versjonen startes på Windows, etter nøkkelen og før første henting, hentes
# Ollama og Gemma uten spørsmål, i bakgrunnen og uten vinduer. Bare start.ps1
# for den ekte versjonen kaller Tilby-KI; demoen og Mac henter aldri Gemma.
#
# Ollama hentes som zip-fila fra Ollamas utgivelse på GitHub og pakkes ut i
# %LOCALAPPDATA%\OSE Signal\Ollama, uten installasjonsprogram og uten
# administratorrettigheter. Installasjonsprogrammet starter Ollama-appen med
# et eget vindu og legger den i Oppstart (kildene står i spesifikasjonen).
# Har brukeren Ollama fra før, brukes den. ollama serve startes uten vindu.
#
# Før noe hentes, sjekkes ledig plass. Mangler plassen, feiler noe, eller
# står en del stille i 20 minutter, skriver vinduet én linje, appen starter
# uten KI-tekst, og ingenting huskes, så neste start prøver igjen. Et «ikke
# nå» fra før 8.47 (data\ki-nei-ekte) gjelder fortsatt.
#
# T1 i gjennomgangen 14.12 (gruppens svar 14.12, «velg 1. Egen port»):
# ollama serve fra vinduet lytter på 127.0.0.1:11435, ikke på 11434, som
# Ollama i Docker for kveldsjobben bruker, og ikke på 8000, som appen bruker.
# 11435 ligger under 49152, der Windows deler ut midlertidige porter og
# Hyper-V og Docker reserverer porter (netsh viser 50000–64821 på maskinen
# 14.12). Adressen skrives i OSE_KI_OLLAMA_URL i .env, så hentingen og
# ki_last.py finner den, og en Ollama hos en annen Windows-bruker på 11434
# får ikke vinduet til å hoppe over installasjonen. Har miljøet eller .env
# en adresse fra før, brukes den, og .env røres ikke.
#
# Testene og CI: OSE_START_SVAR_JA=1 (CI) henter ingenting, med mindre
# OSE_START_KI=1. OSE_START_UTEN_INSTALLASJON=1 henter verken Ollama eller
# Gemma. OSE_START_OLLAMA_URL er adressen til Ollama, OSE_START_OLLAMA_ZIP
# adressen til zip-fila, OSE_START_KI_GRENSE grensen i sekunder og
# OSE_START_LEDIG ledig plass i byte.

$KiModell = 'gemma4:e4b'
$KiStandardUrl = 'http://127.0.0.1:11435'
# Zip-fila fra docs.ollama.com/windows («Standalone CLI»), fra utgivelsen
# v0.40.22 på GitHub. {0} er amd64 eller arm64. Gjennomgangen 14.12,
# ECH11b: en fast versjon, den som prøves på sjekklista og som plassgrensen
# under er regnet for. Byttes versjonen, rettes grensen i samme commit.
$KiZipUrl = 'https://github.com/ollama/ollama/releases/download/v0.40.22/ollama-windows-{0}.zip'
# Grensen for ledig plass (spesifikasjonen, «Grensen for ledig plass»):
# 9,5 GB for gemma4:e4b, den største utgaven Ollama oppgir, 4 GB for Ollama
# («at least 4GB of space for the binary install») og 1,8 GB for zip-fila
# (1 770 695 005 byte i v0.40.22) mens den pakkes ut.
$KiGemmaByte = 9.5e9
$KiOllamaByte = 4e9
$KiZipByte = 1.8e9
# Regel 21: hardt mellomrom foran %.
$Hardt = [char]0x00A0

function Ki-Verdi([string[]]$Linjer, [string]$Navn) {
    # Som python-dotenv: den siste linja gjelder, «export » foran og en
    # kommentar etter « #» tas bort (gjennomgangen av 3.7, ECH2, BH10).
    $verdi = $null
    foreach ($l in $Linjer) {
        if ($l -match ('^\s*(export\s+)?' + [regex]::Escape($Navn) + '\s*=(.*)$')) {
            $v = $Matches[2]
            if ($v -notmatch '^\s*["'']') { $v = ($v -replace '\s+#.*$', '') }
            $verdi = $v.Trim().Trim('"', "'")
        }
    }
    return $verdi
}

function Ki-OllamaUrl([string[]]$Linjer) {
    # Adressen hentingen bruker: miljøet, så .env, så standarden (ECH3).
    if ($env:OSE_START_OLLAMA_URL) { return $env:OSE_START_OLLAMA_URL.TrimEnd('/') }
    if ($env:OSE_KI_OLLAMA_URL) { return $env:OSE_KI_OLLAMA_URL.Trim().TrimEnd('/') }
    $v = Ki-Verdi $Linjer 'OSE_KI_OLLAMA_URL'
    if ($v) { return $v.TrimEnd('/') }
    return $KiStandardUrl
}

function Ki-Vert([string]$Url) {
    # OLLAMA_HOST for ollama serve: adressen og porten vinduet spør (T1).
    $u = [Uri]$Url
    return "$($u.Host):$($u.Port)"
}

function Ki-SkrivUrl([string]$Fil, [string]$Url) {
    # T1: adressen i .env, så hentingen spør den samme porten. De andre
    # linjene står, en tom OSE_KI_OLLAMA_URL= tas bort, og fila skrives
    # som UTF-8 uten BOM med CRLF, som start.ps1 skriver nøkkelen.
    $linjer = @()
    if (Test-Path -LiteralPath $Fil) { $linjer = @(Get-Content -LiteralPath $Fil -Encoding UTF8) }
    $nye = @($linjer | Where-Object { $_ -notmatch '^\s*(export\s+)?OSE_KI_OLLAMA_URL\s*=' }) + "OSE_KI_OLLAMA_URL=$Url"
    [IO.File]::WriteAllText($Fil, (($nye -join "`r`n") + "`r`n"), (New-Object Text.UTF8Encoding($false)))
}

function Ki-OllamaSvarer {
    # $null: svarer ikke. Ellers navnene på modellene Ollama har.
    try {
        $svar = Invoke-RestMethod -Uri ($script:KiUrl + '/api/tags') -TimeoutSec 3 -UseBasicParsing -ErrorAction Stop
    } catch {
        return $null
    }
    $navn = @()
    foreach ($m in @($svar.models)) {
        foreach ($felt in 'name', 'model') {
            $v = "$($m.$felt)"
            if ($v) { $navn += $(if ($v.Contains(':')) { $v } else { "${v}:latest" }) }
        }
    }
    return , $navn
}

function Ki-HarModellen {
    $modeller = Ki-OllamaSvarer
    return ($null -ne $modeller -and $modeller -contains $KiModell)
}

# Story 9.34 (gruppens svar 09.12 kl. 21:08, steg 2): når Gemma er hentet,
# skrives data\ki-modell-klar. Siden leser fila og sier at KI-teksten kommer
# ved neste henting (src/ki_visning.py, MODELL_KLAR_FIL). En feil her
# stopper ingenting. Hentingen eier merket etterpå (merk_klar i
# src/ki_tekst.py, gruppens svar 10.12 kl. 11:40, T3).
function Ki-MerkKlar([string]$Rot) {
    try {
        New-Item -ItemType Directory -Force -Path (Join-Path $Rot 'data') -ErrorAction Stop | Out-Null
        Set-Content -LiteralPath (Join-Path $Rot 'data\ki-modell-klar') -Value 'Modellen er klar. KI-teksten lages ved neste henting.' -Encoding UTF8 -ErrorAction Stop
    } catch { }
}

function Ki-Logg([string]$Tekst) {
    # T5 i gjennomgangen 14.12 (og svaret kl. 01:47): detaljene går til
    # loggfila, som start.ps1 gir i $script:KiLogg. Uten den skrives ingenting.
    # En feil her stopper ingenting.
    if (-not $script:KiLogg) { return }
    try {
        $mappe = Split-Path -Parent $script:KiLogg
        if ($mappe -and -not (Test-Path -LiteralPath $mappe)) { New-Item -ItemType Directory -Force -Path $mappe -ErrorAction Stop | Out-Null }
        [IO.File]::AppendAllText($script:KiLogg, "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') KI: $Tekst`r`n", (New-Object Text.UTF8Encoding($false)))
    } catch { }
}

function Ki-Senere([string]$Hva) {
    # Den ene linja når noe mangler. Ingenting huskes, så neste start prøver igjen.
    Ki-Logg $Hva
    Write-Host "$Hva Appen starter uten KI-tekst. KI-teksten kommer når Gemma er klar, og neste start prøver igjen."
}

function Ki-Grense {
    # 20 minutter uten framgang for hver del. Testene setter sekundene.
    $s = 0
    if ($env:OSE_START_KI_GRENSE -and [int]::TryParse($env:OSE_START_KI_GRENSE, [ref]$s) -and $s -gt 0) { return $s }
    return 1200
}

function Ki-Grensetekst([int]$Sekunder) {
    if ($Sekunder % 60 -eq 0) { return "$($Sekunder / 60) minutter" }
    return "$Sekunder sekunder"
}

function Ki-UtenInstallasjon { return $env:OSE_START_UTEN_INSTALLASJON -eq '1' }

function Ki-Mappe { return (Join-Path $env:LOCALAPPDATA 'OSE Signal') }

function Ki-FinnOllama {
    $c = Get-Command ollama -ErrorAction SilentlyContinue
    if ($c) { return $c.Source }
    # Der installasjonsprogrammet legger den for brukeren og for hele
    # maskinen (gjennomgangen av 3.7, ECH8), og der vinduet pakker ut zip-fila.
    $mapper = @()
    if ($env:LOCALAPPDATA) { $mapper += (Join-Path $env:LOCALAPPDATA 'Programs\Ollama') }
    if ($env:ProgramFiles) { $mapper += (Join-Path $env:ProgramFiles 'Ollama') }
    if ($env:LOCALAPPDATA) { $mapper += (Join-Path (Ki-Mappe) 'Ollama') }
    foreach ($mappe in $mapper) {
        foreach ($fil in 'ollama.exe', 'ollama.cmd') {
            $sti = Join-Path $mappe $fil
            if (Test-Path -LiteralPath $sti) { return $sti }
        }
    }
    # Zip-fila kan ha ollama.exe i en undermappe.
    if ($env:LOCALAPPDATA) {
        $egen = Join-Path (Ki-Mappe) 'Ollama'
        if (Test-Path -LiteralPath $egen) {
            $funnet = Get-ChildItem -LiteralPath $egen -Recurse -File -Include 'ollama.exe', 'ollama.cmd' -ErrorAction SilentlyContinue | Select-Object -First 1
            if ($funnet) { return $funnet.FullName }
        }
    }
    return $null
}

function Ki-StartUtenVindu([string]$Fil, [string]$Argumenter) {
    # Tillegget kl. 00:13: ingen vinduer. Uten skallet og med CreateNoWindow
    # får prosessen verken vindu eller konsoll, og den lever videre når
    # startvinduet lukkes. Start-Process brukes ikke.
    $start = New-Object System.Diagnostics.ProcessStartInfo($Fil, $Argumenter)
    $start.UseShellExecute = $false
    $start.CreateNoWindow = $true
    # T1: ollama serve lytter på adressen vinduet spør, også når brukeren
    # har en annen OLLAMA_HOST i miljøet.
    if ($script:KiUrl) { $start.EnvironmentVariables['OLLAMA_HOST'] = Ki-Vert $script:KiUrl }
    # Gjennomgangen 14.12, T4: arbeidsmappa er Ki-mappa, ikke mappa vinduet
    # står i, så app-mappa kan slettes eller flyttes mens Ollama kjører.
    if ($env:LOCALAPPDATA) {
        try {
            $mappe = Ki-Mappe
            New-Item -ItemType Directory -Force -Path $mappe -ErrorAction Stop | Out-Null
            $start.WorkingDirectory = $mappe
        } catch { }
    }
    return [System.Diagnostics.Process]::Start($start)
}

function Ki-StartOllama([string]$Ollama, [int]$Grense) {
    # Starter ollama serve uten vindu og venter til den svarer, høyst $Grense
    # sekunder. Gir $null når den svarer, ellers linja om hva som mangler.
    # Gjennomgangen 14.12, T3: avslutter ollama serve før den svarer (porten
    # er tatt, eller den krasjer), går vinduet videre med en gang i stedet
    # for å vente hele grensen.
    Write-Host 'Starter Ollama i bakgrunnen …'
    $prosess = Ki-StartUtenVindu $Ollama 'serve'
    $klokke = [Diagnostics.Stopwatch]::StartNew()
    while ($klokke.Elapsed.TotalSeconds -lt $Grense) {
        if ($null -ne (Ki-OllamaSvarer)) { return $null }
        if ($prosess -and $prosess.HasExited) {
            # En annen Ollama kan ha porten og svare nå.
            if ($null -ne (Ki-OllamaSvarer)) { return $null }
            return 'Ollama stoppet med en gang den ble startet.'
        }
        Start-Sleep -Seconds 1
    }
    if ($null -ne (Ki-OllamaSvarer)) { return $null }
    return "Ollama har ikke startet etter $(Ki-Grensetekst $Grense)."
}

function Ki-Disk([string]$Sti) {
    # «C:» for stien, også når mappa ikke finnes ennå.
    return ([IO.Path]::GetPathRoot([IO.Path]::GetFullPath($Sti))).TrimEnd('\')
}

function Ki-Ledig([string]$Disk) {
    # Ledig plass i byte, eller $null når den ikke kan leses.
    $b = 0.0
    if ($env:OSE_START_LEDIG -and [double]::TryParse($env:OSE_START_LEDIG, [Globalization.NumberStyles]::Float, [Globalization.CultureInfo]::InvariantCulture, [ref]$b)) { return $b }
    try { return [double](New-Object IO.DriveInfo ($Disk + '\')).AvailableFreeSpace } catch { return $null }
}

function Ki-GB([double]$Byte) {
    # Én desimal og komma (regel 21).
    return ($Byte / 1e9).ToString('0.0', [Globalization.CultureInfo]::GetCultureInfo('nb-NO'))
}

function Ki-Plass([bool]$TrengerOllama) {
    # Svaret kl. 00:28: plassen sjekkes før noe hentes. Gir $null når den
    # holder, ellers linja om hva som mangler. Ligger modellene og Ollama på
    # hver sin disk, sjekkes hver for seg.
    $modeller = if ($env:OLLAMA_MODELS) { $env:OLLAMA_MODELS } else { Join-Path $env:USERPROFILE '.ollama\models' }
    $behov = [ordered]@{}
    $behov[(Ki-Disk $modeller)] = $KiGemmaByte
    if ($TrengerOllama) {
        $disk = Ki-Disk (Ki-Mappe)
        $foer = 0.0
        if ($behov.Contains($disk)) { $foer = $behov[$disk] }
        $behov[$disk] = $foer + $KiOllamaByte + $KiZipByte
    }
    foreach ($disk in @($behov.Keys)) {
        $ledig = Ki-Ledig $disk
        if ($null -ne $ledig -and $ledig -lt $behov[$disk]) {
            return "Det er ikke nok ledig plass til Ollama og Gemma: de trenger om lag $(Ki-GB $behov[$disk]) GB på $disk, og der er $(Ki-GB $ledig) GB ledig."
        }
    }
    return $null
}

function Ki-Grunnen($Feil) {
    # Den innerste meldingen, uten punktum til slutt.
    $e = $Feil.Exception
    while ($e.InnerException) { $e = $e.InnerException }
    return "$($e.Message)".Trim().TrimEnd('.')
}

function Ki-ErStille($Feil) {
    $e = $Feil.Exception
    while ($e) {
        if ($e -is [TimeoutException]) { return $true }
        $e = $e.InnerException
    }
    return $false
}

function Ki-MB([double]$Byte) {
    # Hele MB, rundet ned, så 100 % aldri viser mer enn totalen, med hardt
    # mellomrom som tusenskille (regel 21).
    $mb = [long][math]::Floor([math]::Max(0.0, $Byte) / 1e6)
    return $mb.ToString('#,0', [Globalization.CultureInfo]::InvariantCulture).Replace(',', $Hardt)
}

function Ki-NyFramdrift {
    return @{ Steg = -5; Tid = [datetime]::MinValue; MB = -1 }
}

function Ki-Framdrift([string]$Navn, [double]$Hentet, [double]$Totalt, $Sist) {
    # T5 i gjennomgangen 14.12 (gruppens svar 14.12): «Henter Gemma … 45 %
    # (4 275 av 9 500 MB)» for hvert femte prosent, aldri bakover. Tregt nett
    # er ikke en feil, så det er ingen samlet tidsgrense, men har det gått
    # 30 sekunder uten et nytt steg, og flere MB er hentet, kommer en linje
    # med prosenten slik den er, så brukeren ser at noe skjer.
    if ($Totalt -le 0) { return }
    $naa = [int][math]::Floor([math]::Min(100.0, [math]::Max(0.0, 100.0 * $Hentet / $Totalt)))
    $steg = [int]([math]::Floor($naa / 5) * 5)
    $mb = [long][math]::Floor([math]::Max(0.0, $Hentet) / 1e6)
    $Prosent = $null
    if ($steg -gt $Sist.Steg) {
        $Prosent = $steg
        $Sist.Steg = $steg
    } elseif ($mb -gt $Sist.MB -and ((Get-Date) - $Sist.Tid).TotalSeconds -ge 30) {
        $Prosent = $naa
    }
    if ($null -eq $Prosent) { return }
    Write-Host "Henter $Navn … $Prosent$Hardt% ($(Ki-MB $Hentet) av $(Ki-MB $Totalt) MB)"
    $Sist.Tid = Get-Date
    $Sist.MB = $mb
}

function Ki-Tls {
    # GitHub krever TLS 1.2, som Windows PowerShell 5.1 ikke alltid slår på selv.
    try { [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12 } catch { }
}

function Ki-Last([string]$Url, [string]$Til, [int]$Grense) {
    # Laster ned $Url til $Til med framdriften. Kommer ingenting på $Grense
    # sekunder, kastes TimeoutException.
    Ki-Tls
    Ki-Logg "Henter $Url"
    $klokke = [Diagnostics.Stopwatch]::StartNew()
    $foresp = [Net.HttpWebRequest]::Create($Url)
    $foresp.Timeout = $Grense * 1000
    $foresp.ReadWriteTimeout = $Grense * 1000
    $foresp.UserAgent = 'OSE-Signal'
    # Gjennomgangen 14.12, ECH11a: en proxy som krever pålogging, får
    # Windows-påloggingen, ellers svarer den 407.
    if ($foresp.Proxy) { $foresp.Proxy.Credentials = [Net.CredentialCache]::DefaultNetworkCredentials }
    try {
        $svar = $foresp.GetResponse()
    } catch {
        if ($klokke.Elapsed.TotalSeconds -ge $Grense * 0.9) { throw (New-Object TimeoutException 'stille') }
        throw
    }
    $ut = $null
    try {
        $total = $svar.ContentLength
        Ki-Logg "Svar $([int]$svar.StatusCode) fra $($svar.ResponseUri), $total byte"
        $inn = $svar.GetResponseStream()
        $ut = [IO.File]::Create($Til)
        $buffer = New-Object byte[] 1048576
        $hentet = 0.0
        $sist = Ki-NyFramdrift
        Ki-Framdrift 'Ollama' 0 $total $sist
        while ($true) {
            $klokke.Restart()
            try {
                $n = $inn.Read($buffer, 0, $buffer.Length)
            } catch {
                if ($klokke.Elapsed.TotalSeconds -ge $Grense * 0.9) { throw (New-Object TimeoutException 'stille') }
                throw
            }
            if ($n -le 0) { break }
            $ut.Write($buffer, 0, $n)
            $hentet += $n
            Ki-Framdrift 'Ollama' $hentet $total $sist
        }
        Ki-Logg "Hentet $hentet byte"
        if ($total -gt 0 -and $hentet -lt $total) { throw (New-Object IO.IOException 'nedlastingen stoppet før den var ferdig') }
    } finally {
        if ($ut) { $ut.Close() }
        $svar.Close()
    }
}

function Ki-ZipUrl([string]$Arkitektur = $env:PROCESSOR_ARCHITECTURE, [string]$W6432 = $env:PROCESSOR_ARCHITEW6432) {
    # Zip-fila for maskinen: arm64 på ARM, også når PowerShell kjører som
    # 32-biters prosess (PROCESSOR_ARCHITEW6432), ellers amd64. Testene
    # setter adressen med OSE_START_OLLAMA_ZIP (gjennomgangen 14.12, TH4).
    if ($env:OSE_START_OLLAMA_ZIP) { return $env:OSE_START_OLLAMA_ZIP }
    $arm = ($Arkitektur -eq 'ARM64') -or ($W6432 -eq 'ARM64')
    return ($KiZipUrl -f $(if ($arm) { 'arm64' } else { 'amd64' }))
}

function Ki-HentOllama([int]$Grense) {
    # Zip-fila pakkes ut i en egen mappe, som så får navnet Ollama, og
    # zip-fila slettes. Gir stien til ollama, eller $null etter linja.
    $mappe = Ki-Mappe
    $zip = Join-Path $mappe 'ollama-windows.zip'
    $ny = Join-Path $mappe 'Ollama.ny'
    $maal = Join-Path $mappe 'Ollama'
    $url = Ki-ZipUrl
    Write-Host 'Henter Ollama, programmet Gemma kjører i. Det legges i brukermappa di og trenger ikke administratorrettigheter.'
    try {
        New-Item -ItemType Directory -Force -Path $mappe -ErrorAction Stop | Out-Null
        Ki-Last $url $zip $Grense
    } catch {
        Remove-Item -LiteralPath $zip -Force -ErrorAction SilentlyContinue
        if (Ki-ErStille $_) {
            Ki-Senere "Ollama har ikke kommet videre på $(Ki-Grensetekst $Grense)."
        } else {
            Ki-Senere "Ollama ble ikke hentet ($(Ki-Grunnen $_)). Sjekk at maskinen er koblet til nettet, og at det er plass på disken."
        }
        return $null
    }
    Write-Host 'Pakker ut Ollama …'
    try {
        if (Test-Path -LiteralPath $ny) { Remove-Item -LiteralPath $ny -Recurse -Force -ErrorAction Stop }
        Add-Type -AssemblyName System.IO.Compression.FileSystem
        [IO.Compression.ZipFile]::ExtractToDirectory($zip, $ny)
        if (Test-Path -LiteralPath $maal) { Remove-Item -LiteralPath $maal -Recurse -Force -ErrorAction Stop }
        Rename-Item -LiteralPath $ny -NewName 'Ollama' -ErrorAction Stop
    } catch {
        Ki-Senere "Ollama kunne ikke pakkes ut ($(Ki-Grunnen $_)). Sjekk at det er plass på disken."
        return $null
    } finally {
        Remove-Item -LiteralPath $zip -Force -ErrorAction SilentlyContinue
        if (Test-Path -LiteralPath $ny) { Remove-Item -LiteralPath $ny -Recurse -Force -ErrorAction SilentlyContinue }
    }
    $ollama = Ki-FinnOllama
    if (-not $ollama) { Ki-Senere 'Ollama kunne ikke pakkes ut (ollama.exe var ikke i zip-fila). Sjekk at det er plass på disken.' }
    return $ollama
}

function Ki-HentGemma([string]$Rot, [int]$Grense) {
    # Gemma hentes gjennom Ollamas /api/pull (docs/api.md hos Ollama), som
    # gir én JSON-linje om gangen med digest, total og completed, og til
    # slutt status success, eller error. Står den stille i $Grense sekunder,
    # stoppes hentingen. Gir om Gemma er hentet.
    $sist = Ki-NyFramdrift
    $alle = 0.0
    $status = ''
    Ki-Logg "Henter $KiModell med $($script:KiUrl)/api/pull"
    $klokke = [Diagnostics.Stopwatch]::StartNew()
    $svar = $null
    $ferdig = $false
    $stille = $false
    $feil = $null
    try {
        $foresp = [Net.HttpWebRequest]::Create($script:KiUrl + '/api/pull')
        $foresp.Method = 'POST'
        $foresp.ContentType = 'application/json'
        # Uten «Expect: 100-continue», som ellers holder igjen kroppen.
        $foresp.ServicePoint.Expect100Continue = $false
        $foresp.Timeout = $Grense * 1000
        $foresp.ReadWriteTimeout = $Grense * 1000
        $kropp = [Text.Encoding]::UTF8.GetBytes((@{ model = $KiModell } | ConvertTo-Json -Compress))
        $foresp.ContentLength = $kropp.Length
        $strom = $foresp.GetRequestStream()
        $strom.Write($kropp, 0, $kropp.Length)
        $strom.Close()
        $svar = $foresp.GetResponse()
        $leser = New-Object IO.StreamReader($svar.GetResponseStream(), [Text.Encoding]::UTF8)
        $totalt = @{}
        $hentet = @{}
        $forrige = ''
        $klokke.Restart()
        while ($true) {
            try {
                $linje = $leser.ReadLine()
            } catch {
                if ($klokke.Elapsed.TotalSeconds -ge $Grense * 0.9) { $stille = $true; break }
                throw
            }
            if ($null -eq $linje) { break }
            if (-not $linje.Trim()) { continue }
            $d = $linje | ConvertFrom-Json
            if ($d.error) { $feil = "$($d.error)".Trim().TrimEnd('.'); Ki-Logg "Ollama: feil: $feil"; break }
            # T5: hvert nytt steg fra Ollama går til loggfila, ikke til vinduet.
            if ("$($d.status)" -ne $status) {
                $status = "$($d.status)"
                Ki-Logg "Ollama: $status$(if ($d.total) { " ($($d.total) byte)" })"
            }
            if ($d.digest -and $d.total) {
                $totalt[$d.digest] = [double]$d.total
                $hentet[$d.digest] = [double]$d.completed
            }
            # Framgang er flere byte eller et nytt steg. Ollama sender linjer
            # også når ingenting kommer, så klokka følger framgangen.
            $sum = 0.0
            foreach ($v in $hentet.Values) { $sum += $v }
            $naa = "$($d.status)|$sum"
            if ($naa -ne $forrige) {
                $forrige = $naa
                $klokke.Restart()
            } elseif ($klokke.Elapsed.TotalSeconds -ge $Grense) {
                $stille = $true
                break
            }
            $alle = 0.0
            foreach ($v in $totalt.Values) { $alle += $v }
            Ki-Framdrift 'Gemma' $sum $alle $sist
            if ($d.status -eq 'success') { $ferdig = $true; break }
        }
    } catch {
        if ($klokke.Elapsed.TotalSeconds -ge $Grense * 0.9) { $stille = $true } else { $feil = Ki-Grunnen $_ }
    } finally {
        if ($svar) { try { $svar.Close() } catch { } }
    }
    if ($stille) { Ki-Senere "Gemma har ikke kommet videre på $(Ki-Grensetekst $Grense)."; return $false }
    if (-not $feil -and -not $ferdig) { $feil = 'hentingen sluttet før den var ferdig' }
    if ($feil) {
        Ki-Senere "Gemma ble ikke hentet ($feil). Sjekk at maskinen er koblet til nettet, og at det er plass på disken."
        return $false
    }
    Ki-Framdrift 'Gemma' $alle $alle $sist
    Write-Host 'Gemma er hentet. Hentingen lager KI-teksten med den, og ingenting sendes ut.'
    Ki-MerkKlar $Rot
    return $true
}

# Story 8.47 (gruppens svar 14.12 kl. 02:05, spørsmål 12): Ki-Forbered
# avgjør først om Gemma hentes, uten å skrive noe i vinduet (utenom «Starter Ollama i
# bakgrunnen …» når en stoppet Ollama må startes for å se om den har
# modellen) og uten å hente noe. Takke-setningen i start.ps1 nevner Gemma bare
# når Ki-HenterGemma sier ja. Ki-Installer skriver beskjeden og henter.
function Ki-Forbered([string]$Rot) {
    $ingen = @{ Henter = $false; Senere = $null }
    if ($env:OS -ne 'Windows_NT') { return $ingen }
    if ($env:OSE_START_SVAR_JA -eq '1' -and $env:OSE_START_KI -ne '1') { return $ingen }
    try {
        # Spørsmål 2 i spesifikasjonen: et svar 3 fra før 8.47 gjelder.
        if (Test-Path -LiteralPath (Join-Path $Rot 'data\ki-nei-ekte')) { return $ingen }
        $env_ = Join-Path $Rot '.env'
        $linjer = @()
        if (Test-Path -LiteralPath $env_) { $linjer = @(Get-Content -LiteralPath $env_ -Encoding UTF8) }
        # Miljøet går foran .env, som i hentingen (ki_innstillinger, ECH3).
        # Med en egen nøkkel til en KI-tjeneste i .env hentes ikke Gemma.
        $tjeneste = if ($null -ne $env:OSE_KI_TJENESTE) { $env:OSE_KI_TJENESTE } else { Ki-Verdi $linjer 'OSE_KI_TJENESTE' }
        if ($null -ne $tjeneste -and $tjeneste.Trim().ToLower() -ne 'lokal') { return $ingen }
        $script:KiUrl = Ki-OllamaUrl $linjer
        # T1: uten en adresse i miljøet eller .env skrives den egne porten i .env.
        if (-not $env:OSE_KI_OLLAMA_URL -and -not (Ki-Verdi $linjer 'OSE_KI_OLLAMA_URL')) { Ki-SkrivUrl $env_ $script:KiUrl }
        $grense = Ki-Grense
        if (Ki-HarModellen) { Ki-MerkKlar $Rot; return $ingen }
        $svarer = $null -ne (Ki-OllamaSvarer)
        $ollama = Ki-FinnOllama
        # Er Ollama der, men stoppet, startes den først. Har den modellen,
        # er det alt.
        if (-not $svarer -and $ollama) {
            $stoppet = Ki-StartOllama $ollama $grense
            if ($stoppet) { return @{ Henter = $false; Senere = $stoppet } }
            $svarer = $true
            if (Ki-HarModellen) { Ki-MerkKlar $Rot; return $ingen }
        }
        # Svaret kl. 00:28: mangler plassen, hentes ingenting.
        $plass = Ki-Plass (-not $svarer)
        if ($plass) { return @{ Henter = $false; Senere = $plass } }
        return @{ Henter = $true; Senere = $null; Svarer = $svarer; Grense = $grense; Rot = $Rot }
    } catch {
        # Feiler noe her, starter appen som før (NFR-04).
        return @{ Henter = $false; Senere = "KI-installasjonen stoppet: $(Ki-Grunnen $_)." }
    }
}

function Ki-HenterGemma($Ki) {
    # Om Gemma faktisk installeres nå.
    return [bool]($Ki.Henter -and -not (Ki-UtenInstallasjon))
}

function Ki-Installer($Ki) {
    if ($Ki.Senere) { Ki-Senere $Ki.Senere; return }
    if (-not $Ki.Henter) { return }
    try {
        Write-Host ''
        Write-Host 'KI-teksten på aksjesidene skrives av Gemma, en gratis språkmodell som kjører på denne maskinen. Ollama og Gemma installeres nå, i bakgrunnen, og ingenting sendes ut.'
        if (-not $Ki.Svarer) {
            if (Ki-UtenInstallasjon) { Ki-Senere 'Ollama er ikke installert (OSE_START_UTEN_INSTALLASJON=1).'; return }
            $ollama = Ki-HentOllama $Ki.Grense
            if (-not $ollama) { return }
            $stoppet = Ki-StartOllama $ollama $Ki.Grense
            if ($stoppet) { Ki-Senere $stoppet; return }
        }
        if (Ki-UtenInstallasjon) { Ki-Senere 'Gemma er ikke hentet (OSE_START_UTEN_INSTALLASJON=1).'; return }
        [void](Ki-HentGemma $Ki.Rot $Ki.Grense)
    } catch {
        # Feiler noe her, starter appen som før (NFR-04).
        Ki-Senere "KI-installasjonen stoppet: $(Ki-Grunnen $_)."
    }
}

function Tilby-KI([string]$Rot) {
    Ki-Installer (Ki-Forbered $Rot)
}
