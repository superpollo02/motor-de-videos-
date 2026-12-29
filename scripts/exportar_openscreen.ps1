param(
    [Parameter(Mandatory = $true)]
    [string]$Proyecto,
    [string]$Salida = "",
    [ValidateSet("medium", "good", "source")]
    [string]$Calidad = "good",
    [ValidateSet(24, 30, 60)]
    [int]$Fps = 30,
    [switch]$AutoZoom,
    [string]$Audio = "",
    [ValidateSet("mix", "replace")]
    [string]$AudioMode = "mix",
    [double]$AudioOffset = 0
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$ExportDir = Join-Path $Root "exportados"
New-Item -ItemType Directory -Force -Path $ExportDir | Out-Null

$ProyectoFull = (Resolve-Path $Proyecto).Path
if (-not $Salida) {
    $baseName = [System.IO.Path]::GetFileNameWithoutExtension($ProyectoFull)
    $Salida = Join-Path $ExportDir ($baseName + ".mp4")
}

$argsList = @(
    "export", $ProyectoFull,
    "-o", $Salida,
    "--quality", $Calidad,
    "--fps", $Fps,
    "--json"
)

if ($AutoZoom) { $argsList += "--auto-zoom" }
if ($Audio) {
    $AudioFull = (Resolve-Path $Audio).Path
    $argsList += @("--audio", $AudioFull, "--audio-mode", $AudioMode, "--audio-offset", $AudioOffset)
}

Write-Host "Exportando: $ProyectoFull -> $Salida..." -ForegroundColor Cyan
& openscreen.exe @argsList
if ($LASTEXITCODE -ne 0) {
    throw "OpenScreen export finalizo con codigo $LASTEXITCODE"
}
Write-Host "Exportacion completa: $Salida" -ForegroundColor Green
