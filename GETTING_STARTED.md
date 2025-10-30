# 🚀 Getting Started with Skutopia

Welcome to Skutopia! This guide will get you creating animations in 5 minutes.

---

## ✅ Quick Setup Check

First, verify everything is working:

```powershell
# Run verification
.\scripts\setup.ps1 -Verify
```

If all checks pass, you're ready! ✅

---

## 📝 Your First Animation (5 Minutes)

### Step 1: Navigate to Projects Folder

```powershell
cd animations\projects
```

### Step 2: Create Your Scene File

Create a new file `hello_world.py`:

```python
from skutopia import Scene, Circle, Text
from skutopia.animation.creation import Create, Write

class HelloWorld(Scene):
    def construct(self):
        # Create a circle
        circle = Circle(color="#3b82f6")
        
        # Create text
        text = Text("Hello, Skutopia!", font_size=48)
        text.next_to(circle, direction=3)  # 3 = UP
        
        # Animate
        self.play(Create(circle))
        self.play(Write(text))
        self.wait(2)
```

### Step 3: Render It!

```powershell
# Quick preview (low quality, fast)
python -m skutopia -pql hello_world.py HelloWorld

# High quality
python -m skutopia -pqh hello_world.py HelloWorld
```

### Step 4: Watch Your Animation! 🎉

The video will automatically play after rendering.

**Output location:**
```
animations\output\videos\hello_world\1080p60\HelloWorld.mp4
```

---

## 🎯 Next Steps

### 1. Explore Examples

```powershell
cd ..\examples

# Try each example
python -m skutopia -pql 01_basic_shapes.py BasicShapes
python -m skutopia -pql 02_text_and_math.py TextAndMath
python -m skutopia -pql 03_transformations.py Transformations
python -m skutopia -pql 04_vector_fields.py VectorFieldDemo
python -m skutopia -pql 05_graphs.py GraphDemo
```

### 2. Use the Template

```powershell
cd ..\projects

# Copy the template
copy template.py my_animation.py

# Edit it
code my_animation.py

# Render it
python -m skutopia -pql my_animation.py MyAnimation
```

### 3. Learn the Basics

**Common Imports:**
```python
# Core
from skutopia import Scene, ThreeDScene

# Shapes
from skutopia import Circle, Square, Triangle, Rectangle, Star

# Text & Math
from skutopia import Text, MathTex

# Animations
from skutopia.animation.creation import Create, Write
from skutopia.animation.transform import Transform
from skutopia.animation.fading import FadeIn, FadeOut

# Colors
from skutopia import RED, BLUE, GREEN, YELLOW, PURPLE

# Directions
from skutopia import UP, DOWN, LEFT, RIGHT
```

**Basic Animation Pattern:**
```python
class MyScene(Scene):
    def construct(self):
        # 1. Create objects
        obj = Circle()
        
        # 2. Position them
        obj.shift(UP * 2)
        
        # 3. Animate
        self.play(Create(obj))
        
        # 4. Wait
        self.wait(1)
```

---

## 🛠️ Useful Commands

### Rendering

```powershell
# Quick preview (low quality)
python -m skutopia -pql scene.py SceneName

# High quality (recommended)
python -m skutopia -pqh scene.py SceneName

# Production quality
python -m skutopia -pqp scene.py SceneName

# Save last frame as image
python -m skutopia -qh -s scene.py SceneName

# Transparent background
python -m skutopia -pqh --transparent scene.py SceneName
```

### Using the Render Script

```powershell
# From project root
.\scripts\render.ps1 animations\projects\my_scene.py MyScene

# With options
.\scripts\render.ps1 animations\projects\my_scene.py MyScene -Quality l
.\scripts\render.ps1 animations\projects\my_scene.py MyScene -NoPreview
.\scripts\render.ps1 animations\projects\my_scene.py MyScene -Transparent
```

---

## 📚 Documentation

- **Main README:** `README.md`
- **Quick Start:** `docs\guides\QUICK_START.md`
- **Troubleshooting:** `docs\guides\TROUBLESHOOTING.md`
- **Examples:** `animations\examples\`
- **Template:** `animations\projects\template.py`

---

## 🎓 For Skutopia Academy

### Vector Field Example

Perfect for educational mathematics content:

```python
from skutopia import Scene, VectorField, NumberPlane
from skutopia.animation.creation import Create
import numpy as np

class MyVectorField(Scene):
    def construct(self):
        # Create plane
        plane = NumberPlane(
            x_range=[-5, 5, 1],
            y_range=[-5, 5, 1]
        )
        
        # Define field (example: rotational)
        def field_func(pos):
            x, y = pos[0], pos[1]
            return np.array([y, -x, 0])
        
        # Create vector field
        field = VectorField(field_func)
        
        # Animate
        self.play(Create(plane))
        self.play(Create(field))
        self.wait(2)
```

Render:
```powershell
python -m skutopia -pqh my_vector_field.py MyVectorField
```

---

## 💡 Tips

1. **Start with `-ql`** (low quality) for quick previews
2. **Use `-qh`** (high quality) for final renders
3. **Check examples** when stuck
4. **Use the template** for new projects
5. **Read error messages** - they're helpful!

---

## 🆘 Common Issues

### "skutopia command not found"
**Solution:** Use `python -m skutopia` instead

### Import errors
**Solution:** 
```powershell
cd skutopia-project\skutopia
pip install -e .
```

### Slow rendering
**Solution:** Use `-ql` for testing, `-qh` only for final

### LaTeX errors
**Solution:** Ensure MiKTeX is installed and in PATH

---

## 🎬 Workflow

```
1. Create scene file in animations\projects\
2. Test with: python -m skutopia -pql file.py Scene
3. Iterate and improve
4. Final render: python -m skutopia -pqh file.py Scene
5. Find output in: animations\output\videos\
```

---

## ✅ You're Ready!

Start creating amazing educational content for Skutopia Academy! 🚀

**Next:** Try the examples in `animations\examples\` or use the template in `animations\projects\template.py`

---

*Skutopia - Empowering education through visualization*
