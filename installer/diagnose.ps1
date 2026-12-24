$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$python = Join-Path $root '.venv\Scripts\python.exe'
if (!(Test-Path $python)) { throw 'Run installer/install.ps1 first' }
& $python -m pip check
if ($LASTEXITCODE -ne 0) { throw 'Dependency check failed' }
& $python -c "from freefall_connect.server import status; print(status())"
if ($LASTEXITCODE -ne 0) { throw 'Import test failed' }
Write-Host 'Local import check passed. MCP transport and desktop still require testing.'
