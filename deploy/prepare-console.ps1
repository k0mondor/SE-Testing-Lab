# Run after dependencies, from the same Compose project as the console.
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$tree = git -C $root rev-parse HEAD:app/deliverable/webconsole/src
if ($LASTEXITCODE -or $tree -notmatch '^[0-9a-f]{40}$') { throw 'Cannot resolve console tree' }
$volume = "sconnect-ui-$tree-$([guid]::NewGuid().ToString('N').Substring(0,8))"
$archive = Join-Path ([IO.Path]::GetTempPath()) "$volume.tar"
try {
 git -C $root archive --format=tar --output=$archive $tree
 if ($LASTEXITCODE) { throw 'Cannot export console sources' }
 $stage = @"
set -eo pipefail
shopt -s nullglob
cd /workspace/deliverable/webconsole/src
test -f node_modules/.modules.yaml
tar -C /console -xf /snapshot.tar
cmp pnpm-lock.yaml /console/pnpm-lock.yaml
cp -a node_modules /console/
tar --exclude=.vite --exclude=.vite-temp -cf - {apps,packages,internal,scripts}/*/node_modules {internal,packages}/*/*/node_modules packages/@core/*/*/node_modules | tar -C /console -xf -
cd /console
test -e apps/console/node_modules/vue/package.json
pnpm run postinstall
test -s internal/vite-config/dist/index.mjs
"@
 docker compose -f (Join-Path $PSScriptRoot 'compose.build.yml') run --no-deps --rm -v "${archive}:/snapshot.tar:ro" -v "${volume}:/console" builder bash -c ($stage.Replace("`r",""))
 if ($LASTEXITCODE) { throw "Snapshot preparation failed for $volume. Check dependencies." }
 $env:SC_CONSOLE_VOLUME = $volume
 Write-Host "Prepared console snapshot. SC_CONSOLE_VOLUME=$volume"
} finally {
 if (Test-Path -LiteralPath $archive) { Remove-Item -LiteralPath $archive }
}
