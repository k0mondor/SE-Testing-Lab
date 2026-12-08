$ErrorActionPreference = 'Stop'
$runtime = Join-Path $PSScriptRoot '.runtime'
New-Item -ItemType Directory -Path $runtime -Force | Out-Null
npm install --prefix $runtime node@24.23.0 @deepseek-ai/dsh@0.2.2-rc.5 --no-audit --no-fund
if ($LASTEXITCODE -ne 0) { throw 'DSH installation failed.' }
Write-Host 'Installed. Run: powershell -ExecutionPolicy Bypass -File agent-team/start.ps1'
