# Story 2.28 del 3 (spec-2-28c, svar 1a): tar bort jobben «OSE Signal
# nattkjøring» fra Oppgaveplanlegging. Kveldshentingen, arbeidskopien, data og
# loggen står. Fila er UTF-8 med BOM, fordi Windows PowerShell 5.1 ellers leser
# æ, ø og å feil.

$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { }

$Navn = 'OSE Signal nattkjøring'

if (Get-ScheduledTask -TaskName $Navn -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $Navn -Confirm:$false
    Write-Host "Jobben «$Navn» er tatt bort."
} else {
    Write-Host "Jobben «$Navn» finnes ikke."
}
