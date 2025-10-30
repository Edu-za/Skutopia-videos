# Quick Render Script for Skutopia
# =================================
# Usage: .\scripts\render.ps1 path/to/scene.py SceneName [-Quality h]

param(
    [Parameter(Mandatory=$true, Position=0)]
    [string]$SceneFile,
    
    [Parameter(Mandatory=$true, Position=1)]
    [string]$SceneName,
    
    [Parameter(Mandatory=$false)]
    [ValidateSet('l', 'm', 'h', 'p', 'k')]
    [string]$Quality = 'h',
    
    [switch]$NoPreview,
    [switch]$SaveLastFrame,
    [switch]$Transparent
)

Write-Host ""
Write-Host "Skutopia Render Script" -ForegroundColor Cyan
Write-Host "======================" -ForegroundColor Cyan
Write-Host ""

# Check if file exists
if (-not (Test-Path $SceneFile)) {
    Write-Host "Error: Scene file not found: $SceneFile" -ForegroundColor Red
    exit 1
}

Write-Host "Scene File: $SceneFile" -ForegroundColor Yellow
Write-Host "Scene Name: $SceneName" -ForegroundColor Yellow
Write-Host "Quality: $Quality" -ForegroundColor Yellow
Write-Host ""

# Build command
$cmd = "python -m skutopia"

# Add preview flag
if (-not $NoPreview) {
    $cmd += " -p"
}

# Add quality flag
$cmd += " -q$Quality"

# Add save last frame
if ($SaveLastFrame) {
    $cmd += " -s"
}

# Add transparent
if ($Transparent) {
    $cmd += " --transparent"
}

# Add scene file and name
$cmd += " `"$SceneFile`" $SceneName"

Write-Host "Running: $cmd" -ForegroundColor Green
Write-Host ""

# Execute
Invoke-Expression $cmd

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "Render complete!" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "Render failed with exit code $LASTEXITCODE" -ForegroundColor Red
}
