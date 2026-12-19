$ErrorActionPreference = "Stop"
$cmd = Get-Content -LiteralPath "$PSScriptRoot/Phim60S.cmd" -Raw -Encoding UTF8
$targets = [regex]::Matches($cmd,'(?im)^:([a-z]+)\s*$') | ForEach-Object { $_.Groups[1].Value }
foreach ($item in [regex]::Matches($cmd,'(?im)\bgoto ([a-z]+)')) {
    if ($targets -notcontains $item.Groups[1].Value) { throw 'Invalid menu target' }
}
if ($cmd -notmatch '/TN Phim60S-YouTube ' -or $cmd -notmatch 'if errorlevel 1 goto menu') {
    throw 'Windows scheduler or safety check missing'
}
if ($cmd -match '(?i)(python|curl|powershell).*https?://') { throw 'Unexpected web execution' }
Write-Output 'Windows menu references checked'
