param([switch]$Check, [int]$Port = 3080)
$ErrorActionPreference = 'Stop'
$runtime = Join-Path $PSScriptRoot '.runtime'
$nodeExe = Join-Path $runtime 'node_modules/node/bin/node.exe'
$dshEntry = Join-Path $runtime 'node_modules/@deepseek-ai/dsh/lib/bin.js'
if (!(Test-Path -LiteralPath $nodeExe) -or !(Test-Path -LiteralPath $dshEntry)) { throw 'Run agent-team/install.ps1 first.' }
$env:DSH_HOME = Join-Path $runtime 'home'
$env:DSH_AGENTS_HOME = Join-Path $runtime 'agents'
$env:PATH = (Split-Path $nodeExe) + [IO.Path]::PathSeparator + $env:PATH
Push-Location (Split-Path $PSScriptRoot -Parent)
try {
  $dshArgs = @('web', '--patch', (Join-Path $PSScriptRoot 'team.patch.yml'))
  if ($Check) { $dshArgs += '--dump-config' } else { $dshArgs += @('--host','127.0.0.1','--port',"$Port",'--no-open') }
  & $nodeExe $dshEntry @dshArgs
  if ($LASTEXITCODE -ne 0) { throw "DSH exited with code $LASTEXITCODE" }
} finally { Pop-Location }
