param(
 [Parameter(Mandatory=$true)][ValidateSet('prepare','image','dependencies','sync','build','infra','initialize','up','check','stop')][string]$Action,
 [string]$ProxyUrl = '',
 [ValidatePattern('^[a-z][a-z0-9_]{0,62}$')][string]$Database = 'sconnect'
)
$ErrorActionPreference='Stop'
$repo=Split-Path $PSScriptRoot -Parent
$build=Join-Path $PSScriptRoot 'compose.build.yml'
$core=Join-Path $PSScriptRoot 'compose.core.yml'
function Invoke-Docker {
 & docker @args
 if ($LASTEXITCODE -ne 0) { throw "Docker command failed ($LASTEXITCODE). Stop and inspect output." }
}
$oldHttp=$env:HTTP_PROXY; $oldHttps=$env:HTTPS_PROXY
try {
 if ($ProxyUrl) { $env:HTTP_PROXY=$ProxyUrl; $env:HTTPS_PROXY=$ProxyUrl }
 switch ($Action) {
  prepare {
   $pythonArgs=@((Join-Path $PSScriptRoot 'prepare.py'),'--database',$Database)
   if ($ProxyUrl) { $pythonArgs+=@('--proxy-url',$ProxyUrl) }
   & python @pythonArgs
   if ($LASTEXITCODE -ne 0) { throw 'Local preparation failed' }
  }
  image { Invoke-Docker compose -f $build build builder }
  dependencies { Invoke-Docker compose -f $build run --rm builder bash -lc 'cd deliverable/webconsole/src && pnpm install --frozen-lockfile --registry https://registry.npmjs.org' }
  sync {
   $running=& docker ps --filter name=deploy-core-1 --format '{{.Names}}'
   if ($running -contains 'deploy-core-1') { throw 'Stop core before synchronizing build sources.' }
   Invoke-Docker volume create deploy_backend-source
   Invoke-Docker compose -f $build run --rm -v deploy_backend-source:/buildroot builder bash -lc 'set -e; tar -C /workspace --exclude=node_modules --exclude=.pnpm-store --exclude=target --exclude=.git -cf - . | tar -C /buildroot -xf -'
  }
  build {
   $running=& docker ps --filter name=deploy-core-1 --format '{{.Names}}'
   if ($running -contains 'deploy-core-1') { throw 'Stop core before rebuilding its runtime volume.' }
   $settings=Join-Path $PSScriptRoot '.local/maven-settings.xml'
   Invoke-Docker compose -f $build run --rm -v deploy_backend-source:/buildroot -v "${settings}:/root/.m2/settings.xml:ro" -v "${PSScriptRoot}:/tools:ro" builder bash /tools/build-backend.sh
  }
  infra {
   & pwsh -NoProfile -File (Join-Path $repo 'app/script/xinfra.ps1') up
   if ($LASTEXITCODE -ne 0) { throw 'Infrastructure startup failed' }
   foreach ($name in @('sconnect-postgres-1','sconnect-redis-1','sconnect-zookeeper-1','sconnect-cassandra-1','sconnect-kafka-1-1','sconnect-kafka-2-1','sconnect-kafka-3-1','sconnect-mailpit-1')) {
    $isRunning=& docker inspect $name --format '{{.State.Running}}'
    if ($LASTEXITCODE -ne 0 -or ([string]$isRunning).Trim() -ne 'true') { throw "Infrastructure container is not running: $name" }
   }
   if ($Database -ne 'sconnect') {
    $exists=& docker exec -u postgres sconnect-postgres-1 psql -d postgres -tAc "SELECT 1 FROM pg_database WHERE datname='$Database'"
    if ($LASTEXITCODE -ne 0) { throw 'Database inspection failed' }
    if (([string]$exists).Trim() -ne '1') { Invoke-Docker exec -u postgres sconnect-postgres-1 psql -d postgres -v ON_ERROR_STOP=1 -c "CREATE DATABASE $Database OWNER postgres;" }
   }
  }
  initialize {
   $envFile=Join-Path $PSScriptRoot '.local/core.env'
   $line=Get-Content -LiteralPath $envFile | Where-Object { $_ -like 'SPRING_DATASOURCE_URL=*' }
   $dbName=($line -split '/')[-1]
   if ($dbName -notmatch '^[a-z][a-z0-9_]{0,62}$') { throw 'Invalid local database name' }
   $count=& docker exec -u postgres sconnect-postgres-1 psql -d $dbName -tAc "SELECT count(*) FROM information_schema.tables WHERE table_schema='public'"
   if ($LASTEXITCODE -ne 0) { throw 'Database inspection failed' }
   if ([int]$count.Trim() -gt 0) { throw 'Database is not empty. Initialization refused; do not reset it automatically.' }
   Invoke-Docker compose -f $core --profile setup run --rm installer
  }
  up { Invoke-Docker compose -f $core up -d core console }
  check {
   Invoke-Docker compose -f $core ps
   foreach ($port in @(28280,28100)) {
    $uri="http://127.0.0.1:$port/api/noauth/setup/state"
    $response=Invoke-RestMethod -Uri $uri -TimeoutSec 20 -NoProxy
    Write-Host "$uri => $($response.status)"
   }
  }
  stop { Invoke-Docker compose -f $core stop core console }
 }
} finally { $env:HTTP_PROXY=$oldHttp; $env:HTTPS_PROXY=$oldHttps }
