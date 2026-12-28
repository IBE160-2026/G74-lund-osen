# Story 2.28 del 3 (spec-2-28c, gruppens svar 27.12 kl. 20:15, 1a og 2b):
# legger inn jobben «OSE Signal nattkjøring» i Oppgaveplanlegging. Skriptet
# ligger i start/, men installeres ikke av storyen. Det kjøres fra hovedkopien,
# med stien til jobbens egen arbeidskopi av main, den samme som kveldshentingen
# bruker. Jobben starter start\kveldshenting.ps1 med -Natt, som bruker
# commiten fra midnatt dagen før, så natta kjører det samme som kvelden før.
# Fila er UTF-8 med BOM, fordi Windows PowerShell 5.1 ellers leser æ, ø og å
# feil.
#
# Hver dag kl. 02:15 lokal tid, etter at kvoten er nullstilt ved midnatt GMT
# (kl. 01 om vinteren og kl. 02 om sommeren). Mangler forrige børsdag, hentes
# den med vurdering og KI-tekst. Finnes den, bruker hentingen 0 kall. Jobben
# vekker PC-en fra dvale (WakeToRun) når strømplanen tillater vekketidtakere.
# Skriptet endrer ingen innstillinger for strøm og dvale. En PC som er slått
# av, eller der ingen er logget inn, vekkes ikke. Da henter snarveien om
# morgenen. Ingen ny kjøring starter mens en går, og tapte kjøringer tas ikke
# igjen, som i kveldshentingen. Kveldshentingen er en egen jobb og røres ikke.
#
# -FoersteDato er første dag jobben går, som åååå-mm-dd. Uten den: i dag. Er
# kl. 02:15 passert, går den første gang natt til i morgen.
# Ta jobben bort med start\ta-bort-nattkjoeringen.ps1.

param(
    [Parameter(Mandatory = $true)]
    [string]$Arbeidskopi,
    [string]$FoersteDato = (Get-Date).ToString('yyyy-MM-dd')
)

$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { }

$Navn = 'OSE Signal nattkjøring'
$Hovedkopi = [System.IO.Path]::GetFullPath((Split-Path -Parent $PSScriptRoot)).TrimEnd('\')
$Arbeidskopi = [System.IO.Path]::GetFullPath($Arbeidskopi).TrimEnd('\')
$Skript = Join-Path $Arbeidskopi 'start\kveldshenting.ps1'

if ($Arbeidskopi -eq $Hovedkopi) {
    Write-Host 'Arbeidskopien kan ikke være hovedkopien. Jobben kjører fra sin egen arbeidskopi av main.'
    exit 1
}
if (-not (Test-Path -LiteralPath $Skript -PathType Leaf)) {
    Write-Host "Fant ikke $Skript."
    exit 1
}
# ECH1 (svaret 27.12 kl. 22:47): jobben kjører skriptet som står i arbeidskopien. Er det
# fra før -Natt, stopper PowerShell ved parameteren før loggen, og natta henter ikke.
if (-not (Select-String -LiteralPath $Skript -Pattern '^\s*\[switch\]\$Natt\b' -Quiet)) {
    Write-Host "$Skript kjenner ikke -Natt ennå. Arbeidskopien står på en commit fra før nattkjøringen kom i main. Legg inn nattkjøringen dagen etter, når kveldsjobben har flyttet arbeidskopien til en commit med den. Ingen jobb er lagt inn."
    exit 1
}
$dato = [datetime]::MinValue
if (-not [datetime]::TryParseExact($FoersteDato, 'yyyy-MM-dd', $null, 'None', [ref]$dato)) {
    Write-Host "FoersteDato må skrives som åååå-mm-dd, for eksempel 2026-12-29. Fikk «$FoersteDato»."
    exit 1
}

$handling = New-ScheduledTaskAction -Execute 'powershell.exe' -WorkingDirectory $Arbeidskopi -Argument (
    "-NoProfile -NonInteractive -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$Skript`" -Hovedkopi `"$Hovedkopi`" -Natt")
$utloeser = New-ScheduledTaskTrigger -Daily -At $dato.Date.AddHours(2).AddMinutes(15)
# Som i legg-inn-kveldshentingen.ps1 (ECH2 i 2.3d): cmdleten lagrer starten i
# UTC. Uten Z er det lokal tid hele året.
$utloeser.StartBoundary = $dato.Date.AddHours(2).AddMinutes(15).ToString('yyyy-MM-ddTHH:mm:ss')
$innstillinger = New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Hours 1) `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -WakeToRun
$innstillinger.StartWhenAvailable = $false
$bruker = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited

Register-ScheduledTask -TaskName $Navn -Action $handling -Trigger $utloeser -Settings $innstillinger -Principal $bruker `
    -Description 'OSE Signal: forrige børsdag om natta (story 2.28). Loggen er i data\logg i hovedkopien.' -Force | Out-Null
Write-Host "Jobben «$Navn» er lagt inn: hver dag kl. 02:15 fra $FoersteDato. Den vekker PC-en fra dvale når strømplanen tillater vekketidtakere."
Write-Host "Den kjører $Skript med -Natt. Loggen er i $(Join-Path $Hovedkopi 'data\logg')."
