$ErrorActionPreference = "Continue"

Write-Host "== Core development tools =="
$commands = @("java", "javac", "mvn", "node", "npm", "python", "git")
foreach ($cmd in $commands) {
    $found = Get-Command $cmd -ErrorAction SilentlyContinue
    if ($found) {
        Write-Host "[OK] $cmd -> $($found.Source)"
    } else {
        Write-Host "[MISSING] $cmd"
    }
}

Write-Host ""
Write-Host "== MongoDB =="
$portableMongod44 = Join-Path $PSScriptRoot "..\.tools\mongodb-server-4.4-msi\MongoDB\Server\4.4\bin\mongod.exe"
$portableMongod70 = Join-Path $PSScriptRoot "..\.tools\mongodb-server\mongodb-win32-x86_64-windows-7.0.23\bin\mongod.exe"
$systemMongod = "C:\Program Files\MongoDB\Server\8.3\bin\mongod.exe"
$mongod = if (Test-Path $portableMongod44) { $portableMongod44 } elseif (Test-Path $portableMongod70) { $portableMongod70 } else { $systemMongod }
$mongosh = Join-Path $PSScriptRoot "..\.tools\mongosh\mongosh-2.8.3-win32-x64\bin\mongosh.exe"

if (Test-Path $mongod) {
    Write-Host "[OK] mongod -> $mongod"
} else {
    Write-Host "[MISSING] mongod"
}

if (Test-Path $mongosh) {
    Write-Host "[OK] mongosh -> $mongosh"
} else {
    Write-Host "[MISSING] mongosh"
}

$svc = Get-Service MongoDB -ErrorAction SilentlyContinue
if ($svc) {
    Write-Host "[INFO] MongoDB Windows service: $($svc.Status), start type: $($svc.StartType)"
} else {
    Write-Host "[INFO] MongoDB Windows service not found"
}

Write-Host ""
Write-Host "== Optional document and diagram tools =="
$optional = @("dot", "pandoc", "obs64", "draw.io", "idea")
foreach ($cmd in $optional) {
    $found = Get-Command $cmd -ErrorAction SilentlyContinue
    if ($found) {
        Write-Host "[OK] $cmd -> $($found.Source)"
    } else {
        Write-Host "[OPTIONAL MISSING] $cmd"
    }
}
