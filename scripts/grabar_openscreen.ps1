param(
    [string]$Nombre = ("captura_" + (Get-Date -Format "yyyyMMdd_HHmmss")),
    [int]$Duracion = 10,
    [int]$Display = 0,
    [string]$Ventana = "",
    [switch]$Mic,
    [switch]$AudioSistema,
    [ValidateSet("editable-overlay", "system")]
    [string]$Cursor = "editable-overlay"
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$CapturasDir = Join-Path $Root "referencias en bruto\capturas"
New-Item -ItemType Directory -Force -Path $CapturasDir | Out-Null

$ProjectPath = Join-Path $CapturasDir ($Nombre + ".openscreen")

$argsList = @(
    "record",
    "--duration", $Duracion,
    "--project", $ProjectPath,
    "--cursor", $Cursor,
    "--json"
)

if ($Ventana) {
    $argsList += @("--window", $Ventana)
} else {
    $argsList += @("--display", $Display)
}
if ($Mic) { $argsList += "--mic" }
if ($AudioSistema) { $argsList += "--system-audio" }

Write-Host "Grabando en: $ProjectPath ($Duracion s)..." -ForegroundColor Cyan
& openscreen.exe @argsList
if ($LASTEXITCODE -ne 0) {
    throw "OpenScreen record finalizo con codigo $LASTEXITCODE"
}
Write-Host "Captura lista: $ProjectPath" -ForegroundColor Green
