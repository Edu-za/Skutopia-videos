# Simple PATH Fix for Skutopia
# =============================

$scriptsDir = "C:\Users\dell\AppData\Roaming\Python\Python313\Scripts"

Write-Host ""
Write-Host "Skutopia PATH Fix" -ForegroundColor Cyan
Write-Host "=================" -ForegroundColor Cyan
Write-Host ""

# Check if directory exists
if (-not (Test-Path $scriptsDir)) {
    Write-Host "Error: Scripts directory not found!" -ForegroundColor Red
    Write-Host "Expected: $scriptsDir" -ForegroundColor Red
    exit 1
}

# Check if skutopia.exe exists
$skutopiaPath = Join-Path $scriptsDir "skutopia.exe"
if (Test-Path $skutopiaPath) {
    Write-Host "Found: $skutopiaPath" -ForegroundColor Green
} else {
    Write-Host "Warning: skutopia.exe not found" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Choose an option:" -ForegroundColor Yellow
Write-Host "  1 - Add to PATH for current session (temporary)"
Write-Host "  2 - Add to PATH permanently (recommended)"
Write-Host "  3 - Exit"
Write-Host ""

$choice = Read-Host "Enter choice (1-3)"

if ($choice -eq "1") {
    # Temporary
    Write-Host ""
    Write-Host "Adding to current session PATH..." -ForegroundColor Yellow
    $env:Path += ";$scriptsDir"
    Write-Host "Done! Test with: skutopia --version" -ForegroundColor Green
    Write-Host ""
    Write-Host "Note: This is temporary. Close PowerShell and it's gone." -ForegroundColor Yellow
}
elseif ($choice -eq "2") {
    # Permanent
    Write-Host ""
    Write-Host "Adding to PATH permanently..." -ForegroundColor Yellow
    
    try {
        $userPath = [Environment]::GetEnvironmentVariable("Path", "User")
        
        if ($userPath -like "*$scriptsDir*") {
            Write-Host "Already in PATH!" -ForegroundColor Green
        }
        else {
            $newPath = $userPath + ";" + $scriptsDir
            [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
            Write-Host "PATH updated!" -ForegroundColor Green
            Write-Host ""
            Write-Host "IMPORTANT: Restart PowerShell for changes to take effect!" -ForegroundColor Yellow
        }
        
        # Also update current session
        $env:Path += ";$scriptsDir"
        Write-Host ""
        Write-Host "Current session also updated. Test now with:" -ForegroundColor Cyan
        Write-Host "  skutopia --version" -ForegroundColor White
        
    }
    catch {
        Write-Host "Error: $_" -ForegroundColor Red
        Write-Host ""
        Write-Host "Try option 1 instead, or run PowerShell as Administrator." -ForegroundColor Yellow
    }
}
else {
    Write-Host "Exiting..." -ForegroundColor Yellow
    exit 0
}

Write-Host ""
