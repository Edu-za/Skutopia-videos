# Skutopia Troubleshooting Guide

## Issue: "skutopia is not recognized as a command"

### Problem
After installing Skutopia with `pip install -e .`, the `skutopia` command is not found.

**Error message:**
```
skutopia : The term 'skutopia' is not recognized as the name of a cmdlet, function, script file, or operable program.
```

### Cause
The Python Scripts directory (`C:\Users\dell\AppData\Roaming\Python\Python313\Scripts`) is not in your system PATH.

### Solutions

#### Solution 1: Use the PATH Fix Script (Recommended)

Run the automated fix script:

```powershell
.\fix_path.ps1
```

Choose option 2 to add to PATH permanently, then restart PowerShell.

#### Solution 2: Add to PATH Manually (Permanent)

1. **Open Environment Variables:**
   - Press `Win + X` → System
   - Click "Advanced system settings"
   - Click "Environment Variables"

2. **Edit User PATH:**
   - Under "User variables", select `Path`
   - Click "Edit"
   - Click "New"
   - Add: `C:\Users\dell\AppData\Roaming\Python\Python313\Scripts`
   - Click "OK" on all dialogs

3. **Restart PowerShell** and test:
   ```powershell
   skutopia --version
   ```

#### Solution 3: Use Full Path (Quick Test)

Run skutopia using the full path:

```powershell
& "C:\Users\dell\AppData\Roaming\Python\Python313\Scripts\skutopia.exe" --version
```

For convenience, create an alias for the current session:

```powershell
Set-Alias skutopia "C:\Users\dell\AppData\Roaming\Python\Python313\Scripts\skutopia.exe"
skutopia --version
```

#### Solution 4: Add to PATH for Current Session Only

Temporary fix (lasts until you close PowerShell):

```powershell
$env:Path += ";C:\Users\dell\AppData\Roaming\Python\Python313\Scripts"
skutopia --version
```

#### Solution 5: Use Python Module Syntax

Run skutopia as a Python module (always works):

```powershell
python -m skutopia --version
python -m skutopia -pql scene.py MyScene
```

### Verification

After applying any solution, verify it works:

```powershell
# Check version
skutopia --version

# Test import
python -c "import skutopia; print('Success!')"

# Run verification script
python verify_installation.py
```

---

## Issue: SyntaxWarning about invalid escape sequence

### Problem
When running the rebranding script, you see:

```
SyntaxWarning: invalid escape sequence '\.'
```

### Solution
This has been fixed in the updated scripts. The warning is harmless but has been corrected.

If you see it, you can:
1. Ignore it (it's just a warning, not an error)
2. Update to the latest version of the scripts

---

## Issue: Import errors after installation

### Problem
```python
ImportError: No module named 'skutopia'
```

### Solution

1. **Verify installation:**
   ```powershell
   pip list | Select-String skutopia
   ```

2. **Reinstall:**
   ```powershell
   cd C:\Users\dell\Desktop\Videos_skutopia\skutopia-project\skutopia
   pip uninstall skutopia
   pip install -e .
   ```

3. **Check Python environment:**
   ```powershell
   python -c "import sys; print(sys.executable)"
   ```

   Make sure you're using the correct Python installation.

---

## Issue: Both manim and skutopia installed

### Problem
Both packages are installed, causing conflicts.

### Solution

**Option 1: Keep both (not recommended)**
- Use different virtual environments
- Be explicit with imports

**Option 2: Uninstall manim (recommended)**
```powershell
pip uninstall manim
```

Then verify only skutopia works:
```powershell
python -c "import skutopia; print('Skutopia OK')"
python -c "import manim"  # Should fail
```

---

## Issue: LaTeX errors when rendering

### Problem
Errors related to LaTeX when using `MathTex` or `Tex`.

### Solution

Install a LaTeX distribution:

**Windows:**
- Download MiKTeX: https://miktex.org/download
- Or TeX Live: https://www.tug.org/texlive/

After installation, restart PowerShell and test:
```powershell
latex --version
```

---

## Issue: FFmpeg errors

### Problem
Errors about FFmpeg when rendering videos.

### Solution

FFmpeg should be auto-installed with skutopia, but if not:

1. **Check if installed:**
   ```powershell
   ffmpeg -version
   ```

2. **Install manually:**
   - Download from: https://ffmpeg.org/download.html
   - Add to PATH
   - Restart PowerShell

---

## Issue: Slow rendering

### Solutions

1. **Use lower quality for testing:**
   ```powershell
   skutopia -pql scene.py MyScene  # Low quality
   ```

2. **Reduce frame rate:**
   Edit `skutopia.cfg`:
   ```ini
   [CLI]
   frame_rate = 30  # Instead of 60
   ```

3. **Use partial rendering:**
   ```python
   # In your scene
   self.skip_animations = True  # Skip to end
   ```

4. **Simplify scenes:**
   - Use fewer objects
   - Reduce animation complexity
   - Use simpler shapes

---

## Issue: Permission errors during installation

### Problem
```
ERROR: Could not install packages due to an OSError: [WinError 5] Access is denied
```

### Solution

**Option 1: User installation (current)**
Already using `--user` flag (automatic when site-packages not writable)

**Option 2: Virtual environment (recommended)**
```powershell
# Create virtual environment
python -m venv skutopia_env

# Activate it
.\skutopia_env\Scripts\Activate.ps1

# Install skutopia
cd C:\Users\dell\Desktop\Videos_skutopia\skutopia-project\skutopia
pip install -e .

# Now skutopia command will work in this environment
skutopia --version
```

**Option 3: Run as Administrator**
- Right-click PowerShell → "Run as Administrator"
- Navigate to skutopia directory
- Run `pip install -e .`

---

## Issue: "Module not found" for skutopia submodules

### Problem
```python
ImportError: cannot import name 'Scene' from 'skutopia'
```

### Solution

1. **Reinstall in editable mode:**
   ```powershell
   cd C:\Users\dell\Desktop\Videos_skutopia\skutopia-project\skutopia
   pip install -e .
   ```

2. **Check package structure:**
   ```powershell
   python -c "import skutopia; print(skutopia.__file__)"
   ```

3. **Verify all files were rebranded:**
   ```powershell
   cd C:\Users\dell\Desktop\Videos_skutopia\skutopia-project\skutopia
   Get-ChildItem -Recurse -Filter "*.py" | Select-String "from manim import" | Select-Object -First 5
   ```

   Should return no results (or very few).

---

## Quick Diagnostic Commands

Run these to diagnose issues:

```powershell
# 1. Check Python version
python --version

# 2. Check pip version
pip --version

# 3. Check if skutopia is installed
pip show skutopia

# 4. Check skutopia location
python -c "import skutopia; print(skutopia.__file__)"

# 5. Check if CLI is accessible
Get-Command skutopia -ErrorAction SilentlyContinue

# 6. Check PATH
$env:Path -split ';' | Select-String Python

# 7. Run full verification
python verify_installation.py --verbose
```

---

## Getting Help

If issues persist:

1. **Run verification script:**
   ```powershell
   python verify_installation.py --verbose
   ```

2. **Check installation checklist:**
   ```powershell
   cd C:\Users\dell\Desktop\Videos_skutopia\skutopia-project\skutopia
   cat INSTALLATION_CHECKLIST.md
   ```

3. **Review rebranding report:**
   ```powershell
   cat REBRANDING_REPORT.md
   ```

4. **Check for common issues:**
   - Python version (need 3.8+)
   - Virtual environment conflicts
   - PATH configuration
   - File permissions

---

## Success Checklist

✅ `python --version` shows 3.8+
✅ `pip show skutopia` shows package info
✅ `skutopia --version` works (or use full path)
✅ `python -c "import skutopia"` works
✅ `python verify_installation.py` passes all tests
✅ Can render a test scene

---

**Most Common Fix:** Run `.\fix_path.ps1` and choose option 2, then restart PowerShell!
