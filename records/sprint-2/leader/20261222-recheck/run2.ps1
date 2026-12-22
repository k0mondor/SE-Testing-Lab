$env:PLAYWRIGHT_PACKAGE="$HOME\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\node_modules\playwright"
$env:ACCOUNTS_FILE=(Resolve-Path ../../s2-rc537762a/deploy/.local/leader-accounts.json).Path
$env:U2_CONSOLE_URL='http://127.0.0.1:28344'
node browser2.mjs
