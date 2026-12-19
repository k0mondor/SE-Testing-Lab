param(
 [Parameter(Mandatory=$true)][ValidateSet('preflight','prepare','image','dependencies','sync','build','infra','initialize','up','check','stop')][string]$Action,
 [string]$ProxyUrl = '',
 [ValidatePattern('^[a-z][a-z0-9_]{0,62}$')][string]$Database = 'sconnect',
 [string]$PythonExecutable = '',
 [ValidateRange(1,900)][int]$ReadyTimeoutSec = 300
)
$ErrorActionPreference='Stop'
$repo=Split-Path $PSScriptRoot -Parent
$build=Join-Path $PSScriptRoot 'compose.build.yml'
$core=Join-Path $PSScriptRoot 'compose.core.yml'
$consoleCompose = @('-f', $core)
if ($env:SC_CONSOLE_VOLUME) {
 $consoleCompose += @('-f', (Join-Path $PSScriptRoot 'compose.snapshot.yml'))
}
function Invoke-Docker {
 & docker @args
 if ($LASTEXITCODE -ne 0) { throw "Docker command failed ($LASTEXITCODE). Stop and inspect output." }
}
# Do not follow redirects to the SPA. Only the setup API can signal readiness.
function Wait-SetupEndpoint {
 param([string]$Service, [int]$Port, [string]$Expected)
 $uri = "http://127.0.0.1:$Port/api/noauth/setup/state"
 $handler = [System.Net.Http.HttpClientHandler]::new()
 $handler.UseProxy = $false
 $handler.AllowAutoRedirect = $false
 $client = [System.Net.Http.HttpClient]::new($handler)
 $client.Timeout = [TimeSpan]::FromSeconds(6)
 $deadline = [System.Threading.CancellationTokenSource]::new($ReadyTimeoutSec * 1000)
 $clock = [Diagnostics.Stopwatch]::StartNew()
 $attempt = 0
 $warm = $Service -eq 'console' -and $Action -eq 'up'
 $stable = 0
 $reason = 'no response'
 try {
  while (!$deadline.IsCancellationRequested) {
   $attempt++
   $reply = $null
   $matched = $false
   try {
    if ($warm -and !$stable) {
     # Trigger Vite module transformation before counting successful proxy probes.
     $entry = $client.GetAsync("http://127.0.0.1:$Port/src/main.ts", $deadline.Token).GetAwaiter().GetResult()
     try {
      if ([int]$entry.StatusCode -ne 200 -or $entry.Content.Headers.ContentType.MediaType -notin @('text/javascript','application/javascript')) {
       throw [System.IO.InvalidDataException]::new('console entry unavailable')
      }
     } finally { $entry.Dispose() }
    }
    $reply = $client.GetAsync($uri, $deadline.Token).GetAwaiter().GetResult()
    if ([int]$reply.StatusCode -ne 200) {
     $reason = "HTTP $([int]$reply.StatusCode)"
    } elseif ($reply.Content.Headers.ContentType.MediaType -ne 'application/json') {
     $reason = 'unexpected Content-Type'
    } else {
     $reason = 'invalid JSON or setup state'
     $body = $reply.Content.ReadAsStringAsync().GetAwaiter().GetResult()
     $data = ConvertFrom-Json -InputObject $body -NoEnumerate -ErrorAction Stop
     if ($data -is [pscustomobject] -and $data.PSObject.Properties.Name -ccontains 'status' -and
         $data.status -is [string] -and $data.status -cin @('READY','ACCOUNT_REQUIRED')) {
      if (!$Expected -or $Expected -ceq $data.status) {
       $matched = $true
       $stable++
       if (!$warm -or $stable -ge 3) {
        Write-Host "$Service => $($data.status) (attempt=$attempt elapsed_ms=$($clock.ElapsedMilliseconds))"
        return $data.status
       }
       $reason = "stability check $stable/3"
      } else { $reason = 'setup state differs from core' }
     }
    }
   } catch [System.OperationCanceledException] {
    $reason = 'request timeout'
   } catch [System.Net.Http.HttpRequestException] {
    $reason = 'connection failed'
   } catch {
    # Error text may include response data. Only log the exception type.
    $reason = $_.Exception.GetType().Name
   } finally {
    if ($reply) { $reply.Dispose() }
   }
   if (!$matched) { $stable = 0 }
   Write-Host "$Service pending (attempt=$attempt elapsed_ms=$($clock.ElapsedMilliseconds) reason=$reason)"
   if ($deadline.Token.WaitHandle.WaitOne($(if ($matched) { 3000 } else { 1000 }))) { break }
  }
  throw "$Service readiness timeout after ${ReadyTimeoutSec}s ($reason). Check service logs. Do not reinitialize."
 } finally {
  $deadline.Dispose()
  $client.Dispose()
 }
}
function Invoke-ProjectPython {
 if ($PythonExecutable) {
  & $PythonExecutable @args
 } elseif (Get-Command python -CommandType Application -ErrorAction SilentlyContinue) {
  & python @args
 } elseif (Get-Command py -CommandType Application -ErrorAction SilentlyContinue) {
  & py -3 @args
 } else {
  throw 'Python 3.10 or newer is required. Install Python or pass -PythonExecutable.'
 }
 if ($LASTEXITCODE -ne 0) { throw "Python command failed ($LASTEXITCODE)." }
}
$oldHttp=$env:HTTP_PROXY; $oldHttps=$env:HTTPS_PROXY
$oldInfraPublishPrefix=$env:INFRA_PUBLISH_PREFIX
try {
 if ($ProxyUrl) { $env:HTTP_PROXY=$ProxyUrl; $env:HTTPS_PROXY=$ProxyUrl }
 switch ($Action) {
  preflight {
   Write-Host "OS: $([Environment]::OSVersion.Version); PowerShell: $($PSVersionTable.PSVersion)"
   Invoke-ProjectPython -c 'import sys; print(sys.version.split()[0]); sys.exit(0 if sys.version_info >= (3, 10) else "Python 3.10 or newer is required")'
   if (-not (Get-Command docker -CommandType Application -ErrorAction SilentlyContinue)) {
    throw 'Docker CLI was not found. Install Docker Desktop and open a new terminal.'
   }
   Invoke-Docker compose version
   Invoke-Docker context show
   $engine = Invoke-Docker version --format '{{.Server.Version}} {{.Server.Os}}'
   if ($engine -notmatch '^\S+ linux$') { throw 'Docker must be running in Linux container mode.' }
   Write-Host "Docker Engine: $engine"
  }
  prepare {
   $pythonArgs=@((Join-Path $PSScriptRoot 'prepare.py'),'--database',$Database)
   if ($ProxyUrl) { $pythonArgs+=@('--proxy-url',$ProxyUrl) }
   Invoke-ProjectPython @pythonArgs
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
   $env:INFRA_PUBLISH_PREFIX='127.0.0.1:'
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
  { $_ -in @('up','check') } {
   if ($Action -eq 'up') {
    Invoke-Docker compose -f $core up -d core
   } else {
    Invoke-Docker compose -f $core ps
   }
   $state = Wait-SetupEndpoint -Service core -Port 28280
   if ($Action -eq 'up') { Invoke-Docker compose @consoleCompose up -d --no-deps console }
   $null = Wait-SetupEndpoint -Service console -Port 28100 -Expected $state
  }
  stop { Invoke-Docker compose -f $core stop core console }
 }
} finally {
 $env:HTTP_PROXY=$oldHttp; $env:HTTPS_PROXY=$oldHttps
 $env:INFRA_PUBLISH_PREFIX=$oldInfraPublishPrefix
}
