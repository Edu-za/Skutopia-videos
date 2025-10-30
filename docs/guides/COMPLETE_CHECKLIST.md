# Complete Skutopia Rebranding Checklist

Use this checklist to ensure all steps are completed successfully.

## 📋 Pre-Rebranding Checklist

- [ ] Python 3.8+ installed and in PATH
- [ ] Git installed and in PATH
- [ ] pip is up to date (`python -m pip install --upgrade pip`)
- [ ] At least 500MB free disk space
- [ ] Internet connection available
- [ ] Reviewed `REBRANDING_README.md`

## 🔄 Rebranding Process

### Phase 1: Clone and Rebrand

- [ ] Run `python rebrand_to_skutopia.py`
- [ ] Script completes without errors
- [ ] `skutopia-project/skutopia/` directory created
- [ ] Package directory renamed from `manim` to `skutopia`
- [ ] Review `REBRANDING_REPORT.md` for summary

### Phase 2: Configuration Updates

- [ ] `pyproject.toml` updated with Skutopia name
- [ ] `setup.cfg` updated (if exists)
- [ ] CLI entry point changed to `skutopia`
- [ ] Repository URLs updated to your GitHub
- [ ] Version numbers preserved
- [ ] Dependencies list intact

### Phase 3: Documentation & Attribution

- [ ] `README.md` includes Skutopia branding
- [ ] Attribution to Manim Community Edition included
- [ ] `LICENSE` file updated with dual copyright
- [ ] Original MIT license text preserved
- [ ] Link to original Manim repository included
- [ ] Documentation configs updated

### Phase 4: File Content Updates

- [ ] Python imports changed: `from manim` → `from skutopia`
- [ ] Package references changed: `manim.` → `skutopia.`
- [ ] CLI commands updated in docs: `manim` → `skutopia`
- [ ] Configuration file references updated
- [ ] No broken imports remain

## 🏗️ Build & Installation

### Build Process

- [ ] Navigate to `skutopia-project/skutopia/`
- [ ] Install build tools: `pip install build`
- [ ] Run `python -m build`
- [ ] Wheel file created: `dist/skutopia-*.whl`
- [ ] Source distribution created: `dist/skutopia-*.tar.gz`
- [ ] No build errors

### Installation

Choose one:

**Option A: Development Install (Recommended for testing)**
- [ ] Run `pip install -e .`
- [ ] Installation completes successfully
- [ ] No error messages

**Option B: Wheel Install (Production)**
- [ ] Run `pip install dist/skutopia-*.whl`
- [ ] Installation completes successfully
- [ ] No error messages

## ✅ Verification Tests

### Basic Tests

- [ ] `skutopia --version` displays version
- [ ] `skutopia --help` shows help text
- [ ] `python -c "import skutopia"` works
- [ ] `python -c "from skutopia import Scene"` works
- [ ] Run `python verify_installation.py` - all tests pass

### Import Tests

- [ ] `from skutopia import Scene` ✓
- [ ] `from skutopia import Circle, Square, Text` ✓
- [ ] `from skutopia.animation import Create, Write` ✓
- [ ] `from skutopia.mobject import Mobject` ✓
- [ ] `from skutopia.utils.color import RED, BLUE` ✓

### CLI Tests

- [ ] `skutopia --version` works
- [ ] `skutopia --help` works
- [ ] `skutopia cfg show` works
- [ ] Can render a test scene (if examples available)

### Rebranding Verification

- [ ] `import manim` fails (or warns if both installed)
- [ ] No `manim` references in package namespace
- [ ] All imports use `skutopia`
- [ ] CLI uses `skutopia` command

## 🎨 Customization (Optional)

### Branding

- [ ] Update logo in `/media/` directory
- [ ] Update documentation logo in `/docs/_static/`
- [ ] Customize color scheme in docs
- [ ] Add custom examples

### Repository Setup

- [ ] Create GitHub repository for Skutopia
- [ ] Update all GitHub URLs in `pyproject.toml`
- [ ] Update repository URLs in `README.md`
- [ ] Add `.gitignore` file
- [ ] Push initial commit

### Documentation

- [ ] Build documentation: `cd docs && make html`
- [ ] Review generated docs
- [ ] Add Skutopia-specific documentation
- [ ] Update examples with Skutopia branding

## 📦 Distribution (Optional)

### Package Distribution

- [ ] Test installation in clean virtual environment
- [ ] Verify all dependencies install correctly
- [ ] Test on different Python versions (3.8, 3.9, 3.10, 3.11)
- [ ] Create release notes
- [ ] Tag version in Git

### PyPI Publishing (If desired)

- [ ] Create PyPI account
- [ ] Install twine: `pip install twine`
- [ ] Check package: `twine check dist/*`
- [ ] Upload to TestPyPI first
- [ ] Test install from TestPyPI
- [ ] Upload to PyPI: `twine upload dist/*`

## 🔄 Project Migration

### Migrate Existing Projects

- [ ] Backup existing Manim projects
- [ ] Run `python migrate_project.py --directory /path/to/project --dry-run`
- [ ] Review proposed changes
- [ ] Run `python migrate_project.py --directory /path/to/project`
- [ ] Test migrated projects render correctly

### Update Your Workflow

- [ ] Update build scripts to use `skutopia`
- [ ] Update CI/CD pipelines
- [ ] Update documentation
- [ ] Update team/collaborators
- [ ] Create migration guide for team

## 📚 Documentation & Training

### Internal Documentation

- [ ] Create internal wiki/docs
- [ ] Document custom features
- [ ] Create example library
- [ ] Write style guide

### Team Training

- [ ] Share `QUICK_START.md` with team
- [ ] Conduct training session
- [ ] Create video tutorials
- [ ] Set up support channel

## 🧪 Testing

### Functional Testing

- [ ] Render simple scene successfully
- [ ] Render complex scene successfully
- [ ] Test 3D scenes
- [ ] Test LaTeX rendering
- [ ] Test image export
- [ ] Test GIF export
- [ ] Test transparent background

### Performance Testing

- [ ] Compare render times with original Manim
- [ ] Test with large scenes
- [ ] Test memory usage
- [ ] Optimize if needed

### Compatibility Testing

- [ ] Test on Windows
- [ ] Test on macOS
- [ ] Test on Linux
- [ ] Test in virtual environments
- [ ] Test with different Python versions

## 🚀 Production Readiness

### Final Checks

- [ ] All tests passing
- [ ] Documentation complete
- [ ] Examples working
- [ ] No known critical bugs
- [ ] Performance acceptable
- [ ] Team trained

### Launch Preparation

- [ ] Announce to team
- [ ] Update project README
- [ ] Create release announcement
- [ ] Prepare support resources
- [ ] Monitor for issues

## 📊 Post-Launch

### Monitoring

- [ ] Track installation issues
- [ ] Monitor performance
- [ ] Collect user feedback
- [ ] Track bug reports

### Maintenance

- [ ] Set up issue tracking
- [ ] Plan update schedule
- [ ] Monitor upstream Manim updates
- [ ] Plan feature additions

## 🎯 Success Criteria

Your rebranding is successful when:

✅ All verification tests pass
✅ Can render animations without errors
✅ No references to "manim" in package
✅ CLI command works correctly
✅ Documentation is accurate
✅ Team can use Skutopia effectively
✅ Proper attribution maintained

## 📝 Notes & Issues

Use this space to track any issues or notes:

```
Date: ___________
Issue: ___________________________________________________________
Resolution: ______________________________________________________

Date: ___________
Issue: ___________________________________________________________
Resolution: ______________________________________________________

Date: ___________
Issue: ___________________________________________________________
Resolution: ______________________________________________________
```

## 🎉 Completion

- [ ] All critical items completed
- [ ] All tests passing
- [ ] Documentation reviewed
- [ ] Team notified
- [ ] Ready for production use

**Rebranding completed by:** ___________________
**Date:** ___________________
**Version:** ___________________

---

**Congratulations on successfully rebranding Manim to Skutopia!** 🎊

For ongoing support, refer to:
- `REBRANDING_README.md` - Main guide
- `QUICK_START.md` - Quick reference
- `MIGRATION_GUIDE.md` - Migration help
- `verify_installation.py` - Verification tool

*Skutopia - Empowering education through visualization*
