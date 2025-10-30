# Manim to Skutopia Rebranding Guide

This directory contains automated tools to rebrand Manim Community Edition into **Skutopia**, 
a customized mathematical animation engine for Skutopia Academy's educational content.

## 🎯 Overview

**Skutopia** is a fork of Manim Community Edition (MIT License) with:
- New package name: `skutopia` (instead of `manim`)
- New CLI command: `skutopia` (instead of `manim`)
- Custom branding for Skutopia Academy
- Full API compatibility with Manim
- Proper attribution to original authors

## 📋 Prerequisites

Before starting, ensure you have:

- ✅ Python 3.8 or higher
- ✅ Git installed and in PATH
- ✅ pip (Python package installer)
- ✅ Internet connection (to clone Manim repository)
- ✅ ~500MB free disk space

## 🚀 Quick Start

### Step 1: Run the Rebranding Script

```bash
# Run the automated rebranding tool
python rebrand_to_skutopia.py
```

This will:
1. Clone Manim Community Edition from GitHub
2. Create a new `skutopia-project` directory
3. Rename all packages and imports
4. Update configuration files
5. Update documentation with proper attribution
6. Create verification checklists and guides

**Default location:** `./skutopia-project/skutopia/`

To specify a custom location:
```bash
python rebrand_to_skutopia.py --target-dir /path/to/your/location
```

### Step 2: Build the Package

```bash
cd skutopia-project/skutopia

# Install build tools
pip install build

# Build the package
python -m build
```

This creates:
- `dist/skutopia-*.whl` - Wheel distribution
- `dist/skutopia-*.tar.gz` - Source distribution

### Step 3: Install Skutopia

```bash
# Option A: Install in development mode (recommended for testing)
pip install -e .

# Option B: Install from wheel
pip install dist/skutopia-*.whl
```

### Step 4: Verify Installation

```bash
# Check version
skutopia --version

# Test import
python -c "from skutopia import Scene, Circle; print('Success!')"

# Render a test scene (if you have example files)
skutopia -pql example.py MyScene
```

## 📁 What Gets Created

After running the rebranding script:

```
skutopia-project/
├── manim-source/          # Original Manim clone (for reference)
└── skutopia/              # Rebranded Skutopia package
    ├── skutopia/          # Main package (renamed from 'manim')
    ├── pyproject.toml     # Updated package config
    ├── setup.cfg          # Updated setup config
    ├── README.md          # New README with attribution
    ├── LICENSE            # MIT license with attribution
    ├── INSTALLATION_CHECKLIST.md
    ├── MIGRATION_GUIDE.md
    └── REBRANDING_REPORT.md
```

## 🔄 Migrating Your Existing Projects

If you have existing Manim animation scripts, use the migration tool:

```bash
# Preview changes (dry run)
python migrate_project.py --directory /path/to/your/animations --dry-run

# Apply migration
python migrate_project.py --directory /path/to/your/animations
```

This automatically updates:
- ✅ Import statements (`from manim` → `from skutopia`)
- ✅ CLI commands in comments/docs
- ✅ Configuration files
- ✅ Documentation files

**Backup:** The script creates automatic backups before modifying files.

## 📝 Manual Migration Example

If you prefer to migrate manually:

**Before (Manim):**
```python
from manim import Scene, Circle, Square
from manim.animation import Create

class MyScene(Scene):
    def construct(self):
        circle = Circle()
        self.play(Create(circle))
```

**After (Skutopia):**
```python
from skutopia import Scene, Circle, Square
from skutopia.animation import Create

class MyScene(Scene):
    def construct(self):
        circle = Circle()
        self.play(Create(circle))
```

**CLI Commands:**
```bash
# Before
manim -pql my_scene.py MyScene

# After
skutopia -pql my_scene.py MyScene
```

## 🎨 Customization

After rebranding, you can customize:

### 1. Update Repository URLs

Edit `skutopia-project/skutopia/pyproject.toml`:
```toml
[project.urls]
Homepage = "https://github.com/YOUR_USERNAME/skutopia"
Documentation = "https://your-docs-site.com"
Repository = "https://github.com/YOUR_USERNAME/skutopia"
```

### 2. Add Custom Logo

Replace logo files in:
- `skutopia/media/` - Logo images
- `skutopia/docs/_static/` - Documentation logo

### 3. Customize Documentation

Edit documentation in:
- `skutopia/docs/` - Sphinx documentation
- `skutopia/README.md` - Main README

### 4. Add Custom Features

The rebranded package is fully functional. You can:
- Add new scene types
- Create custom animations
- Add utility functions
- Extend existing classes

## ✅ Verification Checklist

After installation, verify everything works:

- [ ] `skutopia --version` displays version info
- [ ] `python -c "import skutopia"` works without errors
- [ ] Can render a test scene successfully
- [ ] No import errors for `skutopia.animation`, `skutopia.mobject`, etc.
- [ ] CLI commands work (`skutopia -pql`, `skutopia render`, etc.)

See `INSTALLATION_CHECKLIST.md` in the skutopia directory for detailed tests.

## 📚 Documentation

After rebranding, you'll find these guides in the `skutopia` directory:

- **REBRANDING_REPORT.md** - Summary of all changes made
- **INSTALLATION_CHECKLIST.md** - Step-by-step verification guide
- **MIGRATION_GUIDE.md** - How to migrate existing projects
- **README.md** - Main project documentation

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'manim'"

**Solution:** This is expected! Update your imports to use `skutopia`:
```python
# Old
from manim import Scene

# New
from skutopia import Scene
```

### Issue: CLI command not found

**Solution:** Reinstall with:
```bash
pip install --force-reinstall -e .
```

Or ensure your Python Scripts directory is in PATH.

### Issue: Build fails

**Solution:** Install build dependencies:
```bash
pip install --upgrade pip setuptools wheel build
```

### Issue: Import errors after installation

**Solution:** Uninstall and reinstall:
```bash
pip uninstall skutopia
pip install -e .
```

## 📄 License & Attribution

Skutopia is based on **Manim Community Edition**, released under the MIT License.

**Original Project:**
- Repository: https://github.com/ManimCommunity/manim
- License: MIT
- Copyright: Manim Community Developers

**Skutopia:**
- Maintains MIT License
- Adds copyright for Skutopia Academy
- Preserves all attribution to original authors
- Includes credit line in README and LICENSE

## 🤝 Contributing

To contribute to Skutopia:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

- **Documentation:** [Your docs URL]
- **Issues:** [Your GitHub issues URL]
- **Community:** [Your community URL]

## 🎓 About Skutopia Academy

Skutopia is developed for creating educational mathematics content for 
Skutopia Academy, focusing on high-quality visualizations for Zambian students.

---

## Quick Command Reference

```bash
# Rebrand Manim to Skutopia
python rebrand_to_skutopia.py

# Build the package
cd skutopia-project/skutopia
python -m build

# Install for development
pip install -e .

# Install from wheel
pip install dist/skutopia-*.whl

# Migrate existing projects
python migrate_project.py --directory /path/to/animations

# Test installation
skutopia --version
python -c "import skutopia; print('Success!')"

# Render a scene
skutopia -pql my_scene.py MyScene
```

---

**Ready to start?** Run `python rebrand_to_skutopia.py` to begin! 🚀
