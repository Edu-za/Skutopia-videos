# Skutopia Rebranding Toolkit - Index

Welcome to the **Skutopia Rebranding Toolkit**! This collection of tools and documentation will help you rebrand Manim Community Edition into Skutopia, a customized mathematical animation engine for Skutopia Academy.

## 📚 Documentation Overview

### 🚀 Getting Started (Read First!)

1. **[REBRANDING_README.md](REBRANDING_README.md)** - Main guide
   - Complete overview of the rebranding process
   - Prerequisites and requirements
   - Step-by-step instructions
   - Troubleshooting guide

2. **[QUICK_START.md](QUICK_START.md)** - Fast track guide
   - 3-step installation
   - Your first animation
   - Common commands
   - Quick examples

3. **[COMPLETE_CHECKLIST.md](COMPLETE_CHECKLIST.md)** - Comprehensive checklist
   - Pre-rebranding checks
   - Build and installation steps
   - Verification tests
   - Post-launch monitoring

### 🛠️ Tools & Scripts

#### Main Rebranding Tool

**[rebrand_to_skutopia.py](rebrand_to_skutopia.py)** - Primary automation script
- Clones Manim Community Edition
- Performs complete rebranding
- Updates all files and configurations
- Creates documentation

**Usage:**
```bash
python rebrand_to_skutopia.py [--target-dir PATH]
```

**Windows PowerShell:**
```powershell
.\rebrand_to_skutopia.ps1 [-TargetDir PATH]
```

#### Migration Tool

**[migrate_project.py](migrate_project.py)** - Project migration script
- Migrates existing Manim projects to Skutopia
- Updates imports and CLI commands
- Creates automatic backups
- Supports dry-run mode

**Usage:**
```bash
# Preview changes
python migrate_project.py --directory /path/to/project --dry-run

# Apply migration
python migrate_project.py --directory /path/to/project
```

#### Verification Tool

**[verify_installation.py](verify_installation.py)** - Installation verification
- Comprehensive installation tests
- Import verification
- CLI command testing
- Dependency checks

**Usage:**
```bash
python verify_installation.py [--verbose]
```

### 📖 Reference Documentation

**[MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)** - Created after rebranding
- How to migrate from Manim to Skutopia
- Import statement updates
- CLI command changes
- Automated migration script

**[INSTALLATION_CHECKLIST.md](INSTALLATION_CHECKLIST.md)** - Created after rebranding
- Step-by-step installation verification
- Test scenarios
- Troubleshooting steps
- Success criteria

**[REBRANDING_REPORT.md](REBRANDING_REPORT.md)** - Created after rebranding
- Summary of all changes made
- Next steps
- Build instructions
- Important files modified

### ⚙️ Configuration

**[skutopia_example_config.cfg](skutopia_example_config.cfg)** - Example configuration
- CLI default settings
- Output directory configuration
- FFmpeg settings
- Custom Skutopia settings

## 🎯 Quick Navigation

### I want to...

#### ...rebrand Manim to Skutopia
1. Read [REBRANDING_README.md](REBRANDING_README.md)
2. Run `python rebrand_to_skutopia.py`
3. Follow the on-screen instructions

#### ...get started quickly
1. Read [QUICK_START.md](QUICK_START.md)
2. Run the 3-step installation
3. Create your first animation

#### ...migrate my existing Manim projects
1. Read [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md) (created after rebranding)
2. Run `python migrate_project.py --directory /path/to/project`
3. Test your migrated projects

#### ...verify my installation
1. Run `python verify_installation.py`
2. Check all tests pass
3. Follow [INSTALLATION_CHECKLIST.md](INSTALLATION_CHECKLIST.md)

#### ...understand what changed
1. Read [REBRANDING_REPORT.md](REBRANDING_REPORT.md) (created after rebranding)
2. Review the changes log
3. Check modified files

## 📋 Rebranding Process Flow

```
1. Prerequisites Check
   ↓
2. Run rebrand_to_skutopia.py
   ↓
3. Script clones Manim CE
   ↓
4. Automated rebranding
   ↓
5. Build package
   ↓
6. Install Skutopia
   ↓
7. Verify installation
   ↓
8. Migrate projects (optional)
   ↓
9. Start creating!
```

## 🎓 What is Skutopia?

**Skutopia** is a rebranded version of Manim Community Edition, customized for Skutopia Academy's educational content creation needs.

### Key Features

- ✅ Same powerful animation engine as Manim
- ✅ New package name: `skutopia`
- ✅ New CLI command: `skutopia`
- ✅ Custom branding for Skutopia Academy
- ✅ Full API compatibility with Manim
- ✅ Proper MIT license attribution
- ✅ Educational focus

### What Changes?

**Package Name:**
- Old: `from manim import Scene`
- New: `from skutopia import Scene`

**CLI Command:**
- Old: `manim -pql scene.py MyScene`
- New: `skutopia -pql scene.py MyScene`

**Branding:**
- Documentation updated
- Logo customizable
- Configuration files renamed

### What Stays the Same?

✅ All functionality
✅ API compatibility
✅ Scene structure
✅ Animation syntax
✅ Dependencies
✅ Configuration options
✅ Output formats

## 📦 Deliverables

After running the rebranding process, you'll have:

### Core Package
- ✅ `skutopia/` - Main package directory
- ✅ `pyproject.toml` - Package configuration
- ✅ `setup.cfg` - Setup configuration
- ✅ `LICENSE` - MIT license with attribution
- ✅ `README.md` - Project documentation

### Distribution Files
- ✅ `dist/skutopia-*.whl` - Wheel distribution
- ✅ `dist/skutopia-*.tar.gz` - Source distribution

### Documentation
- ✅ `REBRANDING_REPORT.md` - Changes summary
- ✅ `INSTALLATION_CHECKLIST.md` - Verification guide
- ✅ `MIGRATION_GUIDE.md` - Migration instructions

### Tools
- ✅ Automated rebranding script
- ✅ Project migration script
- ✅ Installation verification script

## 🔧 System Requirements

### Minimum Requirements
- Python 3.8 or higher
- Git
- pip
- 500MB free disk space
- Internet connection (for initial clone)

### Recommended
- Python 3.10+
- Virtual environment
- LaTeX distribution (for math rendering)
- FFmpeg (usually auto-installed)

### Operating Systems
- ✅ Windows 10/11
- ✅ macOS 10.14+
- ✅ Linux (Ubuntu 20.04+, etc.)

## 🎬 Example Usage

### After Installation

```python
from skutopia import Scene, Circle, Text
from skutopia.animation import Create, Write

class HelloWorld(Scene):
    def construct(self):
        circle = Circle()
        text = Text("Hello, Skutopia!")
        
        self.play(Create(circle))
        self.play(Write(text))
        self.wait()
```

Render:
```bash
skutopia -pql hello.py HelloWorld
```

## 📞 Support & Resources

### Documentation Files
- Main guide: `REBRANDING_README.md`
- Quick start: `QUICK_START.md`
- Checklist: `COMPLETE_CHECKLIST.md`

### Tools
- Rebranding: `rebrand_to_skutopia.py`
- Migration: `migrate_project.py`
- Verification: `verify_installation.py`

### After Rebranding
- Changes report: `skutopia-project/skutopia/REBRANDING_REPORT.md`
- Installation guide: `skutopia-project/skutopia/INSTALLATION_CHECKLIST.md`
- Migration guide: `skutopia-project/skutopia/MIGRATION_GUIDE.md`

## 🎯 Next Steps

1. **Read** [REBRANDING_README.md](REBRANDING_README.md)
2. **Run** `python rebrand_to_skutopia.py`
3. **Build** the package
4. **Install** Skutopia
5. **Verify** with `python verify_installation.py`
6. **Create** your first animation!

## 📄 License & Attribution

This rebranding toolkit helps you create **Skutopia**, a derivative work of:

**Manim Community Edition**
- Repository: https://github.com/ManimCommunity/manim
- License: MIT
- Copyright: Manim Community Developers

**Skutopia** maintains the MIT license and includes proper attribution to the original authors.

## ✨ Features of This Toolkit

- 🤖 **Fully Automated** - One command does everything
- 🔄 **Reversible** - Backups created automatically
- ✅ **Verified** - Comprehensive testing tools
- 📚 **Documented** - Extensive guides and examples
- 🛡️ **Safe** - Dry-run mode for testing
- 🎯 **Complete** - Handles all aspects of rebranding

## 🎉 Ready to Start?

Choose your path:

### Fast Track (Experienced Users)
```bash
python rebrand_to_skutopia.py
cd skutopia-project/skutopia
pip install -e .
skutopia --version
```

### Guided Path (First Time)
1. Open [REBRANDING_README.md](REBRANDING_README.md)
2. Follow step-by-step instructions
3. Use [COMPLETE_CHECKLIST.md](COMPLETE_CHECKLIST.md)

### Learning Path (Want to Understand)
1. Read [QUICK_START.md](QUICK_START.md)
2. Review example configuration
3. Explore the scripts
4. Run with `--help` flags

---

**Welcome to Skutopia!** 🚀

*Empowering education through mathematical visualization*

---

## 📊 File Structure

```
Videos_skutopia/
├── INDEX.md (this file)
├── REBRANDING_README.md
├── QUICK_START.md
├── COMPLETE_CHECKLIST.md
├── rebrand_to_skutopia.py
├── rebrand_to_skutopia.ps1
├── migrate_project.py
├── verify_installation.py
├── skutopia_example_config.cfg
└── skutopia-project/ (created after running script)
    ├── manim-source/
    └── skutopia/
        ├── skutopia/
        ├── pyproject.toml
        ├── LICENSE
        ├── README.md
        ├── REBRANDING_REPORT.md
        ├── INSTALLATION_CHECKLIST.md
        └── MIGRATION_GUIDE.md
```

---

**Last Updated:** 2025
**Version:** 1.0
**For:** Skutopia Academy
