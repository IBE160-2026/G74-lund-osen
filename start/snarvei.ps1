# Story 3.6 (del C, gruppens svar 10.11 kl. 14:07, og tillegget om demoen
# kl. 15:57): snarveien «OSE Signal» på skrivebordet i Windows, med ikonet,
# og «OSE Signal (demo)» for demoen. Snarveien starter versjonen som
# dobbeltklikket gjør: «Start den ekte versjonen.cmd» eller «Start demoen.cmd».
#
# Story 8.47 (gruppens svar 13.12 kl. 21:55 og 14.12 kl. 00:12): vinduet spør
# ikke lenger. start.ps1 kaller Snarvei-Og-Nettleser når appen svarer, og
# snarveien lages før nettleseren åpnes. Starter den en annen kopi av samme
# versjon, starter den denne kopien etterpå (spørsmål 3 i spesifikasjonen).
# Et nei fra før 8.47 (data\snarvei-nei-<versjon> og -nei-flytt-<versjon>)
# gjelder fortsatt. Etter nettleseren står lenken «Trykk her for å åpne OSE
# Signal».
#
# OSE_SKRIVEBORD er skrivebordet (testene gir en midlertidig mappe), og
# OSE_START_SVAR_JA=1 (CI) gir ingen snarvei.

function Snarvei-Navn([string]$Versjon) {
    if ($Versjon -eq 'demo') { return 'OSE Signal (demo)' }
    return 'OSE Signal'
}

function Lag-Snarvei([string]$Versjon, [string]$Rot) {
    if ($env:OS -ne 'Windows_NT') { return }
    if ($env:OSE_START_SVAR_JA -eq '1') { return }
    $navn = Snarvei-Navn $Versjon
    $skrivebord = $env:OSE_SKRIVEBORD
    if (-not $skrivebord) { $skrivebord = [Environment]::GetFolderPath('Desktop') }
    if (-not $skrivebord -or -not (Test-Path -LiteralPath $skrivebord)) { return }
    $lnk = Join-Path $skrivebord "$navn.lnk"
    $fil = if ($Versjon -eq 'demo') { 'Start demoen.cmd' } else { 'Start den ekte versjonen.cmd' }
    $her = Join-Path $Rot $fil
    # Finnes snarveien og starter den denne kopien, skjer ingenting. Peker
    # den på en mappe som er slettet, er den død, og da lages den på nytt
    # (gjennomgangen av 3.6, BH2). Peker den på samme startfil i en annen
    # kopi som finnes, starter den denne kopien etterpå. En snarvei brukeren
    # har laget til noe annet, står (gjennomgangen, ECH3).
    $annen = $null
    if (Test-Path -LiteralPath $lnk) {
        $maal = $null
        try { $maal = (New-Object -ComObject WScript.Shell).CreateShortcut($lnk).TargetPath } catch { }
        if (-not $maal) { return }
        $lik = $false
        try { $lik = [IO.Path]::GetFullPath($maal) -ieq [IO.Path]::GetFullPath($her) } catch { }
        if ($lik) { return }
        if (Test-Path -LiteralPath $maal) {
            if ((Split-Path -Leaf $maal) -ne $fil) { return }
            $annen = Split-Path -Parent $maal
        }
    }
    # Et nei fra før 8.47 huskes i data-mappa til denne kopien. Et nei til å
    # la snarveien starte denne kopien har sin egen fil, så en snarvei som
    # senere blir død, lages på nytt (gjennomgangen av 3.6, ECH1).
    if ($annen) { $huske = Join-Path $Rot "data\snarvei-nei-flytt-$Versjon" }
    else { $huske = Join-Path $Rot "data\snarvei-nei-$Versjon" }
    if (Test-Path -LiteralPath $huske) { return }
    $skall = New-Object -ComObject WScript.Shell
    $snarvei = $skall.CreateShortcut($lnk)
    $snarvei.TargetPath = $her
    $snarvei.Arguments = ''
    $snarvei.WorkingDirectory = $Rot
    $snarvei.IconLocation = (Join-Path $Rot 'src\static\ikon.ico') + ',0'
    $snarvei.Description = $navn
    $snarvei.Save()
    if ($annen) { Write-Host "Snarveien «$navn» starter nå denne kopien." }
    else { Write-Host "Snarveien «$navn» ligger på skrivebordet." }
}

function Kan-Lenke {
    # En lenke med tekst (OSC 8) kan trykkes på i Windows Terminal, som setter
    # WT_SESSION. Vinduet må da tolke escape-sekvenser, og det slås på her.
    # I det gamle konsollvinduet, eller når utskriften går til en fil, gir
    # den $false (spørsmål 6 i spesifikasjonen).
    if (-not $env:WT_SESSION) { return $false }
    try {
        if (-not ('OseSignal.Konsoll' -as [type])) {
            Add-Type -Namespace OseSignal -Name Konsoll -MemberDefinition @'
[DllImport("kernel32.dll", SetLastError = true)] public static extern IntPtr GetStdHandle(int nStdHandle);
[DllImport("kernel32.dll", SetLastError = true)] public static extern bool GetConsoleMode(IntPtr hConsoleHandle, out uint lpMode);
[DllImport("kernel32.dll", SetLastError = true)] public static extern bool SetConsoleMode(IntPtr hConsoleHandle, uint dwMode);
'@
        }
        $ut = [OseSignal.Konsoll]::GetStdHandle(-11)
        $modus = [uint32]0
        if (-not [OseSignal.Konsoll]::GetConsoleMode($ut, [ref]$modus)) { return $false }
        # ENABLE_VIRTUAL_TERMINAL_PROCESSING
        return [OseSignal.Konsoll]::SetConsoleMode($ut, ($modus -bor 0x0004))
    } catch {
        return $false
    }
}

function Skriv-Lenke([string]$Adresse) {
    # Gruppens tekst 14.12 kl. 00:12: «Trykk her for å åpne OSE Signal», uten
    # adressen. Svaret kl. 01:22: det gamle konsollvinduet, der ingen tekst kan
    # trykkes på, får gruppens linje i stedet, den eneste med adressen.
    if (Kan-Lenke) {
        $e = [char]27
        Write-Host "$e]8;;$Adresse$e\Trykk her for å åpne OSE Signal$e]8;;$e\"
    } else {
        Write-Host 'OSE Signal åpnes i nettleseren. Åpnet den seg ikke, skriv ose-signal.localhost:8000 i adresselinja.'
    }
}

# Story 3.7 (svaret 11.11 kl. 22:07) og 8.47: når appen svarer, lages
# snarveien først, så åpnes nettleseren, og så står lenken. Har appen
# stoppet, skjer ingenting av det; beskjeden kommer fra start.ps1 som før.
# $Kjoerer sier om appen kjører, og $Aapne åpner nettleseren, så testene kan
# prøve rekkefølgen med en falsk nettleser.
function Snarvei-Og-Nettleser([string]$Versjon, [string]$Rot, [scriptblock]$Kjoerer, [scriptblock]$Aapne, [string]$Adresse) {
    if (-not (& $Kjoerer)) { return }
    # Gjennomgangen av 3.7 (ECH6, VG8): en feil i snarveien stopper ikke
    # appen, og nettleseren åpnes likevel.
    try { Lag-Snarvei $Versjon $Rot } catch { Write-Host "Snarveien kunne ikke lages: $($_.Exception.Message) Appen kjører som før." }
    if (-not (& $Kjoerer)) { return }
    if ($env:OSE_START_UTEN_NETTLESER -ne '1') { & $Aapne }
    if ($Adresse) { Skriv-Lenke $Adresse }
}
