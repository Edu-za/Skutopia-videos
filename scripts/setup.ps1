# Skutopia Setup and Verification Script
# ========================================

param(
    [switch]$AddToPath,
    [switch]$Verify,
    [switch]$Help
)

if ($Help) {
    Write-Host @"
Skutopia Setup Script
=====================

Usage:
    .\scripts\setup.ps1 [-AddToPath] [-Verify] [-Help]

Options:
    -AddToPath    Add Skutopia Scripts to PATH
    -Verify       Verify Skutopia installation
    -Help         Show this help message

Examples:
    .\scripts\setup.ps1 -Verify
    .\scripts\setup.ps1 -AddToPath

"@
    exit 0
}

Write-Host ""
Write-Host "Skutopia Setup" -ForegroundColor Cyan
Write-Host "==============" -ForegroundColor Cyan
Write-Host ""

if ($AddToPath) {
    Write-Host "Adding Skutopia to PATH..." -ForegroundColor Yellow
    Write-Host ""
    
    $scriptsDir = "C:\Users\dell\AppData\Roaming\Python\Python313\Scripts"
    
    if (-not (Test-Path $scriptsDir)) {
        Write-Host "Error: Scripts directory not found!" -ForegroundColor Red
        Write-Host "Expected: $scriptsDir" -ForegroundColor Red
        exit 1
    }
    
    try {
        $userPath = [Environment]::GetEnvironmentVariable("Path", "User")
        
        if ($userPath -like "*$scriptsDir*") {
            Write-Host "Already in PATH!" -ForegroundColor Green
        } else {
            $newPath = $userPath + ";" + $scriptsDir
            [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
            Write-Host "PATH updated!" -ForegroundColor Green
            Write-Host ""
            Write-Host "IMPORTANT: Restart PowerShell for changes to take effect!" -ForegroundColor Yellow
        }
        
        # Also update current session
        $env:Path += ";$scriptsDir"
        Write-Host ""
        Write-Host "Current session updated. Test with: skutopia --version" -ForegroundColor Cyan
        
    } catch {
        Write-Host "Error: $_" -ForegroundColor Red
        Write-Host ""
        Write-Host "Try running PowerShell as Administrator." -ForegroundColor Yellow
    }
}

if ($Verify) {
    Write-Host "Verifying Skutopia installation..." -ForegroundColor Yellow
    Write-Host ""
    
    # Test Python
    Write-Host "Checking Python..." -ForegroundColor Cyan
    try {
        $pythonVersion = python --version 2>&1
        Write-Host "  OK: $pythonVersion" -ForegroundColor Green
    } catch {
        Write-Host "  FAIL: Python not found" -ForegroundColor Red
        exit 1
    }
    
    # Test Skutopia import
    Write-Host "Checking Skutopia import..." -ForegroundColor Cyan
    $result = python -c "import skutopia; print('OK')" 2>&1
    if ($result -like "*OK*") {
        Write-Host "  OK: Skutopia can be imported" -ForegroundColor Green
    } else {
        Write-Host "  FAIL: Cannot import skutopia" -ForegroundColor Red
        Write-Host "  Run: cd skutopia-project\skutopia && pip install -e ." -ForegroundColor Yellow
        exit 1
    }
    
    # Test CLI
    Write-Host "Checking CLI..." -ForegroundColor Cyan
    $result = python -m skutopia --version 2>&1
    if ($result -like "*Skutopia*") {
        Write-Host "  OK: CLI works (python -m skutopia)" -ForegroundColor Green
    } else {
        Write-Host "  FAIL: CLI not working" -ForegroundColor Red
        exit 1
    }
    
    Write-Host ""
    Write-Host "All checks passed!" -ForegroundColor Green
    Write-Host ""
    Write-Host "You can use Skutopia with:" -ForegroundColor Cyan
    Write-Host "  python -m skutopia -pql scene.py MyScene" -ForegroundColor White
}

if (-not $AddToPath -and -not $Verify) {
    Write-Host "No action specified. Use -Help for usage information." -ForegroundColor Yellow
}

Write-Host ""
