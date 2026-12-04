[CmdletBinding()]
param(
    [string]$Name = '*'
)

$ErrorActionPreference = 'Stop'
$services = @(Get-Service -Name $Name | Sort-Object Name | Select-Object Name, DisplayName, @{ Name = 'Status'; Expression = { $_.Status.ToString() } })
[ordered]@{
    capturedAt = [DateTimeOffset]::UtcNow.ToString('o')
    count = $services.Count
    services = $services
} | ConvertTo-Json -Depth 3
