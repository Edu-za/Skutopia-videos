# Skutopia Installation Verification Checklist

## Pre-Installation Checks

- [ ] Python 3.8 or higher installed
- [ ] pip is up to date (`python -m pip install --upgrade pip`)
- [ ] Virtual environment created (recommended)

## Installation Steps

### Option 1: Install from source (Development)

```bash
cd skutopia
pip install -e .
```

### Option 2: Install from wheel (Production)

```bash
pip install dist/skutopia-*.whl
```

## Verification Tests

### 1. Package Import Test

```python
python -c "import skutopia; print(skutopia.__version__)"
```

**Expected:** Version number prints without errors

### 2. CLI Command Test

```bash
skutopia --version
```

**Expected:** Skutopia version information displays

### 3. Basic Rendering Test

Create a test file `test_scene.py`:

```python
from skutopia import Scene, Circle, Square
from skutopia.animation import Create, Transform

class TestScene(Scene):
    def construct(self):
        circle = Circle()
        square = Square()
        self.play(Create(circle))
        self.play(Transform(circle, square))
```

Render it:

```bash
skutopia -pql test_scene.py TestScene
```

**Expected:** Video renders and plays successfully

### 4. Import Compatibility Test

```python
# Test that old manim imports DON'T work (confirms clean rebrand)
python -c "import manim"  # Should fail

# Test that new imports DO work
python -c "from skutopia import Scene, Circle; print('Success!')"
```

**Expected:** First command fails, second succeeds

### 5. Configuration Test

```bash
skutopia cfg show
```

**Expected:** Configuration displays with Skutopia branding

## Clean Environment Test

For a complete verification, test in a fresh virtual environment:

```bash
# Create fresh environment
python -m venv test_env

# Activate it
# Windows:
test_env\Scripts\activate
# Linux/Mac:
source test_env/bin/activate

# Install Skutopia
pip install /path/to/skutopia/dist/skutopia-*.whl

# Run verification tests above
```

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'manim'"

**Solution:** This is expected! All imports should use `skutopia` now.
Update your code: `from manim import ...` → `from skutopia import ...`

### Issue: CLI command not found

**Solution:** Ensure the installation directory is in your PATH, or reinstall with:
```bash
pip install --force-reinstall -e .
```

### Issue: Import errors for internal modules

**Solution:** Rebuild the package:
```bash
pip uninstall skutopia
pip install -e .
```

## Success Criteria

✅ All import tests pass
✅ CLI command works
✅ Test scene renders successfully
✅ No references to "manim" in package namespace
✅ Documentation builds without errors (if applicable)

## Post-Installation

- [ ] Run your existing animation scripts (update imports first!)
- [ ] Check that output quality matches expectations
- [ ] Verify custom configurations work
- [ ] Test with your specific use cases

---

**Note:** Remember to update all your existing scripts to use `skutopia` instead of `manim` imports!
