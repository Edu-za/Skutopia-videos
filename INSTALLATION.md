# Installing Skutopia on Your Device

**Complete installation guide for Skutopia Academy interns**

---

## System Requirements

- **Operating System:** Windows 10/11, macOS, or Linux
- **Python:** Version 3.8 or higher
- **RAM:** Minimum 4GB (8GB recommended)
- **Storage:** At least 2GB free space
- **Internet:** Required for initial setup

---

## Windows Installation

### Step 1: Install Python

1. **Download Python:**
   - Go to [python.org/downloads](https://www.python.org/downloads/)
   - Download Python 3.11 or newer
   - **Important:** Check "Add Python to PATH" during installation

2. **Verify Python:**
   ```powershell
   python --version
   ```
   Should show: `Python 3.11.x` or higher

### Step 2: Install Git

1. **Download Git:**
   - Go to [git-scm.com](https://git-scm.com/download/win)
   - Download and install Git for Windows
   - Use default settings

2. **Verify Git:**
   ```powershell
   git --version
   ```

### Step 3: Install LaTeX (For Math Equations)

1. **Download MiKTeX:**
   - Go to [miktex.org](https://miktex.org/download)
   - Download and install MiKTeX
   - Choose "Install missing packages automatically"

2. **Verify LaTeX:**
   ```powershell
   latex --version
   ```

### Step 4: Install FFmpeg (For Video Rendering)

1. **Download FFmpeg:**
   - Go to [ffmpeg.org/download.html](https://ffmpeg.org/download.html)
   - Download Windows build
   - Extract to `C:\ffmpeg`

2. **Add to PATH:**
   - Search "Environment Variables" in Windows
   - Edit "Path" variable
   - Add: `C:\ffmpeg\bin`
   - Restart PowerShell

3. **Verify FFmpeg:**
   ```powershell
   ffmpeg -version
   ```

### Step 5: Clone Skutopia Repository

```powershell
# Navigate to where you want to install
cd Desktop

# Clone the repository
git clone https://github.com/Edu-za/Skutopia-videos.git

# Enter the directory
cd Skutopia-videos
```

### Step 6: Install Skutopia

```powershell
# Navigate to the Skutopia package
cd skutopia-project\skutopia

# Install Skutopia
pip install -e .
```

This will take a few minutes as it downloads all dependencies.

### Step 7: Verify Installation

```powershell
# Go back to project root
cd ..\..

# Run verification
.\scripts\setup.ps1 -Verify
```

All checks should pass!

---

## macOS Installation

### Step 1: Install Homebrew (Package Manager)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Step 2: Install Dependencies

```bash
# Install Python, Git, LaTeX, and FFmpeg
brew install python git mactex ffmpeg

# Verify installations
python3 --version
git --version
latex --version
ffmpeg -version
```

### Step 3: Clone Repository

```bash
# Navigate to where you want to install
cd ~/Desktop

# Clone the repository
git clone https://github.com/Edu-za/Skutopia-videos.git

# Enter the directory
cd Skutopia-videos
```

### Step 4: Install Skutopia

```bash
# Navigate to the Skutopia package
cd skutopia-project/skutopia

# Install Skutopia
pip3 install -e .
```

### Step 5: Verify Installation

```bash
# Go back to project root
cd ../..

# Run verification
python3 scripts/verify_installation.py
```

---

## Linux Installation (Ubuntu/Debian)

### Step 1: Update System

```bash
sudo apt update
sudo apt upgrade
```

### Step 2: Install Dependencies

```bash
# Install Python and build tools
sudo apt install python3 python3-pip python3-dev

# Install Git
sudo apt install git

# Install LaTeX
sudo apt install texlive texlive-latex-extra

# Install FFmpeg
sudo apt install ffmpeg

# Install Cairo and Pango (required for rendering)
sudo apt install libcairo2-dev libpango1.0-dev

# Verify installations
python3 --version
git --version
latex --version
ffmpeg -version
```

### Step 3: Clone Repository

```bash
# Navigate to where you want to install
cd ~/Desktop

# Clone the repository
git clone https://github.com/Edu-za/Skutopia-videos.git

# Enter the directory
cd Skutopia-videos
```

### Step 4: Install Skutopia

```bash
# Navigate to the Skutopia package
cd skutopia-project/skutopia

# Install Skutopia
pip3 install -e .
```

### Step 5: Verify Installation

```bash
# Go back to project root
cd ../..

# Run verification
python3 scripts/verify_installation.py
```

---

## Post-Installation Setup

### Configure Your Workspace

1. **Navigate to project root:**
   ```bash
   cd Skutopia-videos  # or wherever you cloned it
   ```

2. **Read the intern guide:**
   ```bash
   cat FOR_INTERNS.md
   ```

3. **Try your first example:**
   ```bash
   cd animations/examples
   python -m skutopia -pql 01_basic_shapes.py BasicShapes
   ```

---

## Troubleshooting

### Python Not Found

**Windows:**
- Reinstall Python with "Add to PATH" checked
- Restart your terminal

**macOS/Linux:**
- Use `python3` instead of `python`
- Use `pip3` instead of `pip`

### "pip is not recognized"

```bash
python -m pip install --upgrade pip
```

### LaTeX Errors

**Windows:**
- Ensure MiKTeX is installed
- Run MiKTeX Console and update packages

**macOS:**
- Install MacTeX: `brew install --cask mactex`

**Linux:**
- Install full TeX Live: `sudo apt install texlive-full`

### FFmpeg Not Found

**Windows:**
- Verify FFmpeg is in PATH
- Restart terminal after adding to PATH

**macOS/Linux:**
- Reinstall: `brew install ffmpeg` or `sudo apt install ffmpeg`

### Import Errors

```bash
# Reinstall Skutopia
cd skutopia-project/skutopia
pip install -e . --force-reinstall
```

### Permission Errors

**Windows:**
- Run PowerShell as Administrator

**macOS/Linux:**
- Use `pip3 install --user -e .` instead

---

## Updating Skutopia

To get the latest version:

```bash
# Navigate to project root
cd Skutopia-videos

# Pull latest changes
git pull origin main

# Reinstall (if needed)
cd skutopia-project/skutopia
pip install -e . --upgrade
```

---

## Verifying Your Installation

Run this command from the project root:

```bash
# Windows
.\scripts\setup.ps1 -Verify

# macOS/Linux
python3 scripts/verify_installation.py
```

You should see:
- ✅ Python version OK
- ✅ Skutopia import OK
- ✅ CLI works

---

## Getting Started

Once installed:

1. **Read the guides:**
   - `FOR_INTERNS.md` - Your main guide
   - `GETTING_STARTED.md` - Quick tutorial

2. **Try examples:**
   ```bash
   cd animations/examples
   python -m skutopia -pql 01_basic_shapes.py BasicShapes
   ```

3. **Create your own:**
   ```bash
   cd animations/projects
   cp template.py my_animation.py
   # Edit my_animation.py
   python -m skutopia -pql my_animation.py MyAnimation
   ```

---

## System-Specific Notes

### Windows

- Use PowerShell (not Command Prompt)
- Paths use backslashes: `animations\projects`
- Run scripts: `.\scripts\setup.ps1`

### macOS/Linux

- Use Terminal
- Paths use forward slashes: `animations/projects`
- Use `python3` and `pip3`
- May need `sudo` for some installations

---

## Minimum vs Recommended Setup

### Minimum (For Testing)

- Python 3.8+
- Git
- FFmpeg
- 4GB RAM

**Can render:** Low quality animations

### Recommended (For Production)

- Python 3.11+
- Git
- LaTeX (MiKTeX/MacTeX/TeXLive)
- FFmpeg
- 8GB+ RAM
- SSD storage

**Can render:** High quality with math equations

---

## Getting Help

### Installation Issues

1. Check this guide's Troubleshooting section
2. Verify all dependencies are installed
3. Try reinstalling Skutopia
4. Ask your supervisor

### After Installation

1. Read `FOR_INTERNS.md`
2. Check `GETTING_STARTED.md`
3. Try the examples
4. Ask questions!

---

## Quick Reference

### Essential Commands

```bash
# Verify installation
python -m skutopia --version

# Test import
python -c "import skutopia; print('OK')"

# Render animation (low quality)
python -m skutopia -pql scene.py SceneName

# Render animation (high quality)
python -m skutopia -pqh scene.py SceneName
```

### File Locations

- **Your work:** `animations/projects/`
- **Examples:** `animations/examples/`
- **Output:** `animations/output/videos/`

---

## Success Checklist

- [ ] Python 3.8+ installed
- [ ] Git installed
- [ ] LaTeX installed (optional but recommended)
- [ ] FFmpeg installed
- [ ] Repository cloned
- [ ] Skutopia installed (`pip install -e .`)
- [ ] Verification passed (`setup.ps1 -Verify`)
- [ ] First example rendered successfully
- [ ] Read `FOR_INTERNS.md`

---

**You're ready to create amazing educational content!**

*Skutopia - The Success Academy*
