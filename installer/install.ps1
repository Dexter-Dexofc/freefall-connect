$ErrorActionPreference = 'Stop'
if ($env:OS -ne 'Windows_NT') { throw 'Windows required' }
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$answer = Read-Host 'Install reviewed Freefall Connect alpha locally? (yes/no)'
if ($answer -ne 'yes') { exit 1 }
py -3.11 -m venv .venv
if ($LASTEXITCODE -ne 0) { throw 'Virtual environment creation failed' }
& .\.venv\Scripts\python.exe -m pip install .
if ($LASTEXITCODE -ne 0) { throw 'Installation failed' }
Write-Host 'Installed locally. Follow docs/INSTALL.md to register the MCP server. No remote access enabled.'
