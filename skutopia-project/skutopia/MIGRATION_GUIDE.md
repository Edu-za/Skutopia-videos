# Migrating from Manim to Skutopia

This guide helps you migrate your existing Manim projects to Skutopia.

## Quick Migration

### 1. Update Imports

**Before (Manim):**
```python
from manim import Scene, Circle, Square
from manim.animation import Create
import manim as mn
```

**After (Skutopia):**
```python
from skutopia import Scene, Circle, Square
from skutopia.animation import Create
import skutopia as sk
```

### 2. Update CLI Commands

**Before:**
```bash
manim -pql my_scene.py MyScene
manim render my_scene.py MyScene
```

**After:**
```bash
skutopia -pql my_scene.py MyScene
skutopia render my_scene.py MyScene
```

### 3. Update Configuration Files

If you have a `manim.cfg` file, rename it to `skutopia.cfg` (optional, but recommended for clarity).

## Automated Migration Script

Use this Python script to automatically update your project files:

```python
#!/usr/bin/env python3
import re
from pathlib import Path

def migrate_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace imports
    content = re.sub(r'from manim import', 'from skutopia import', content)
    content = re.sub(r'import manim', 'import skutopia', content)
    content = re.sub(r'manim\.', 'skutopia.', content)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✓ Migrated {file_path}")

# Migrate all Python files in current directory
for py_file in Path('.').rglob('*.py'):
    migrate_file(py_file)
```

## What Stays the Same

✅ **All functionality** - Skutopia maintains 100% API compatibility
✅ **Scene structure** - Your `construct()` methods work unchanged
✅ **Animation syntax** - All animations work identically
✅ **Configuration options** - Same config parameters
✅ **Output formats** - Same video/image export options

## What Changes

❌ **Package name** - `manim` → `skutopia`
❌ **CLI command** - `manim` → `skutopia`
❌ **Import statements** - Must use `skutopia`

## Compatibility Notes

- **No backward compatibility**: You cannot mix `manim` and `skutopia` imports
- **Clean installation**: Uninstall `manim` before installing `skutopia` to avoid conflicts
- **Dependencies**: All dependencies remain the same

## Testing Your Migration

1. **Backup your project** before migrating
2. **Update all imports** using the script above or manually
3. **Test render** a simple scene first
4. **Verify output** matches your expectations
5. **Update documentation** in your project

## Example Migration

**Original Manim Script:**
```python
from manim import *

class MyScene(Scene):
    def construct(self):
        circle = Circle()
        self.play(Create(circle))
```

**Migrated Skutopia Script:**
```python
from skutopia import *

class MyScene(Scene):
    def construct(self):
        circle = Circle()
        self.play(Create(circle))
```

That's it! The code is identical except for the import.

## Getting Help

- Check the documentation at [your docs URL]
- Report issues at [your GitHub issues URL]
- Join the community at [your community URL]

---

*Skutopia maintains full compatibility with Manim Community Edition's API*
