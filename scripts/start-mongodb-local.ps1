$ErrorActionPreference = "Stop"

$portableMongod44 = Join-Path $PSScriptRoot "..\.tools\mongodb-server-4.4-msi\MongoDB\Server\4.4\bin\mongod.exe"
$portableMongod70 = Join-Path $PSScriptRoot "..\.tools\mongodb-server\mongodb-win32-x86_64-windows-7.0.23\bin\mongod.exe"
$systemMongod = "C:\Program Files\MongoDB\Server\8.3\bin\mongod.exe"
$mongod = if (Test-Path $portableMongod44) { $portableMongod44 } elseif (Test-Path $portableMongod70) { $portableMongod70 } else { $systemMongod }
$dbpath = Join-Path $PSScriptRoot "..\.runtime\mongodb\data"
$logpath = Join-Path $PSScriptRoot "..\.runtime\mongodb\mongod.log"

if (!(Test-Path $mongod)) {
    throw "mongod.exe not found: $mongod"
}

New-Item -ItemType Directory -Force -Path $dbpath | Out-Null
New-Item -ItemType Directory -Force -Path (Split-Path $logpath) | Out-Null

Write-Host "Starting MongoDB local instance..."
Write-Host "Data path: $dbpath"
Write-Host "Log path:  $logpath"
Write-Host "URL:       mongodb://127.0.0.1:27017"

& $mongod --dbpath $dbpath --bind_ip 127.0.0.1 --port 27017 --logpath $logpath --logappend --wiredTigerCacheSizeGB 1
