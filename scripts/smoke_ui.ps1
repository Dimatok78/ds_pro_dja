# Browser smoke check (headless Edge).
# Catches hydration errors that a plain HTTP request to SSR does not show.
#
# Usage:  powershell -ExecutionPolicy Bypass -File .\scripts\smoke_ui.ps1 [-Base http://localhost:3000]
# (ASCII only: Windows PowerShell 5.1 reads UTF-8 scripts without BOM as ANSI)

param(
    [string]$Base = "http://localhost:3000"
)

$edgeCandidates = @(
    "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "C:\Program Files\Microsoft\Edge\Application\msedge.exe"
)
$edge = $edgeCandidates | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $edge) {
    Write-Host "Edge not found - smoke check skipped"
    exit 0
}

$pages = @("/", "/catalog", "/catalog/point-sources", "/series/cx", "/product/ds-proaudio-taura-8", "/status")
$temp = Join-Path $env:TEMP "dsproaudio-smoke.html"
$failed = 0

foreach ($page in $pages) {
    & $edge --headless=new --disable-gpu --no-sandbox --virtual-time-budget=10000 --dump-dom "$Base$page" 2>$null |
        Out-File -FilePath $temp -Encoding utf8
    $html = Get-Content -LiteralPath $temp -Raw -Encoding utf8
    $hasError = $html -match "container--narrow error-page"
    $hasContent = $html -match "<h1"

    if ($hasError -or -not $hasContent) {
        Write-Host "FAIL $page (error page: $hasError, content: $hasContent)"
        $failed++
    }
    else {
        Write-Host "OK   $page"
    }
}

Remove-Item $temp -Force -ErrorAction SilentlyContinue
if ($failed -gt 0) {
    Write-Host "Failed pages: $failed"
    exit 1
}
Write-Host "All pages rendered without errors."
