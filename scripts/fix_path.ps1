# Fix PATH for Skutopia CLI
# =========================
# This script adds Python Scripts directory to your PATH

Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host "Skutopia PATH Fix Utility" -ForegroundColor Cyan
Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host ""

# Get Python Scripts directory
$pythonScriptsDir = "C:\Users\dell\AppData\Roaming\Python\Python313\Scripts"

Write-Host "Python Scripts directory: $pythonScriptsDir" -ForegroundColor Yellow
Write-Host ""

# Check if directory exists
if (-not (Test-Path $pythonScriptsDir)) {
    Write-Host "❌ Scripts directory not found!" -ForegroundColor Red
    Write-Host "Expected: $pythonScriptsDir" -ForegroundColor Red
    exit 1
}

# Check if skutopia.exe exists
$skutopiaExe = Join-Path $pythonScriptsDir "skutopia.exe"
if (Test-Path $skutopiaExe) {
    Write-Host "✓ Found skutopia.exe" -ForegroundColor Green
} else {
    Write-Host "⚠ skutopia.exe not found in Scripts directory" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Choose an option:" -ForegroundColor Cyan
Write-Host "1. Add to PATH for current session only (temporary)" -ForegroundColor White
Write-Host "2. Add to PATH permanently (recommended)" -ForegroundColor White
Write-Host "3. Run skutopia using full path (no PATH change)" -ForegroundColor White
Write-Host "4. Exit" -ForegroundColor White
Write-Host ""

$choice = Read-Host "Enter choice (1-4)"

switch ($choice) {
    "1" {
        # Temporary - current session only
        Write-Host ""
        Write-Host "Adding to PATH for current session..." -ForegroundColor Yellow
        $env:Path += ";$pythonScriptsDir"
        Write-Host "✓ PATH updated for this session" -ForegroundColor Green
        Write-Host ""
        Write-Host "Test it:" -ForegroundColor Cyan
        Write-Host "  skutopia --version" -ForegroundColor White
        Write-Host ""
        Write-Host "Note: This change is temporary and will be lost when you close PowerShell." -ForegroundColor Yellow
    }
    
    "2" {
        # Permanent - requires admin or user PATH modification
        Write-Host ""
        Write-Host "Adding to PATH permanently..." -ForegroundColor Yellow
        
        try {
            # Get current user PATH
            $currentPath = [Environment]::GetEnvironmentVariable("Path", "User")
            
            # Check if already in PATH
            if ($currentPath -like "*$pythonScriptsDir*") {
                Write-Host "✓ Directory already in PATH" -ForegroundColor Green
            } else {
                # Add to PATH
                $newPath = "$currentPath;$pythonScriptsDir"
                [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
                
                Write-Host "✓ PATH updated permanently" -ForegroundColor Green
                Write-Host ""
                Write-Host "⚠ IMPORTANT: You need to restart PowerShell for changes to take effect!" -ForegroundColor Yellow
                Write-Host ""
                Write-Host "After restarting PowerShell, test with:" -ForegroundColor Cyan
                Write-Host "  skutopia --version" -ForegroundColor White
            }
            
            # Also update current session
            $env:Path += ";$pythonScriptsDir"
            Write-Host ""
            Write-Host "✓ Also updated current session" -ForegroundColor Green
            Write-Host "You can test now with: skutopia --version" -ForegroundColor Cyan
            
        } catch {
            Write-Host "❌ Failed to update PATH: $_" -ForegroundColor Red
            Write-Host ""
            Write-Host "Try running PowerShell as Administrator, or use option 1 or 3." -ForegroundColor Yellow
        }
    }
    
    "3" {
        # Use full path
        Write-Host ""
        Write-Host "You can run skutopia using the full path:" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "  & `"$skutopiaExe`" --version" -ForegroundColor White
        Write-Host "  & `"$skutopiaExe`" -pql scene.py MyScene" -ForegroundColor White
        Write-Host ""
        Write-Host "Or create an alias for this session:" -ForegroundColor Cyan
        Write-Host "  Set-Alias skutopia `"$skutopiaExe`"" -ForegroundColor White
        Write-Host ""
        
        # Create alias for current session
        Set-Alias skutopia "$skutopiaExe" -Scope Global
        Write-Host "✓ Alias created for this session" -ForegroundColor Green
        Write-Host "You can now use: skutopia --version" -ForegroundColor Cyan
    }
    
    "4" {
        Write-Host "Exiting..." -ForegroundColor Yellow
        exit 0
    }
    
    default {
        Write-Host "Invalid choice. Exiting..." -ForegroundColor Red
        exit 1
    }
}

Write-Host ""
Write-Host "=" * 60 -ForegroundColor Green
Write-Host "Done!" -ForegroundColor Green
Write-Host "=" * 60 -ForegroundColor Green
