$ErrorActionPreference = "Stop"

$mongosh = Join-Path $PSScriptRoot "..\.tools\mongosh\mongosh-2.8.3-win32-x64\bin\mongosh.exe"
if (!(Test-Path $mongosh)) {
    throw "mongosh.exe not found: $mongosh"
}

& $mongosh "mongodb://127.0.0.1:27017"
