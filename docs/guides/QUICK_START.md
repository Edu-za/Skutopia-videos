# Skutopia Quick Start Guide

Get up and running with Skutopia in minutes!

## 🚀 Installation (3 Steps)

### Step 1: Run Rebranding Script

```bash
python rebrand_to_skutopia.py
```

Wait for the script to complete (~2-5 minutes depending on internet speed).

### Step 2: Build & Install

```bash
cd skutopia-project/skutopia
pip install -e .
```

### Step 3: Verify

```bash
skutopia --version
python verify_installation.py
```

✅ If verification passes, you're ready to create animations!

---

## 📝 Your First Animation

### 1. Create a Python file: `hello_skutopia.py`

```python
from skutopia import Scene, Text, Circle, Square
from skutopia.animation import Write, Create, Transform

class HelloSkutopia(Scene):
    def construct(self):
        # Create text
        title = Text("Hello, Skutopia!", font_size=48)
        self.play(Write(title))
        self.wait(1)
        
        # Transform to subtitle
        subtitle = Text("Mathematical Animations Made Easy", font_size=32)
        self.play(Transform(title, subtitle))
        self.wait(1)
        
        # Create shapes
        circle = Circle()
        square = Square()
        
        self.play(Create(circle))
        self.wait(0.5)
        self.play(Transform(circle, square))
        self.wait(1)
```

### 2. Render the animation

```bash
skutopia -pql hello_skutopia.py HelloSkutopia
```

**Flags explained:**
- `-p` = Preview after rendering
- `-q` = Quality (l=low, m=medium, h=high)
- `-l` = Low quality (faster rendering)

### 3. Watch your animation! 🎉

The video will automatically play after rendering.

---

## 🎨 More Examples

### Mathematical Equation

```python
from skutopia import Scene, MathTex
from skutopia.animation import Write

class EquationScene(Scene):
    def construct(self):
        equation = MathTex(r"e^{i\pi} + 1 = 0")
        self.play(Write(equation))
        self.wait(2)
```

Render:
```bash
skutopia -pqm equation_scene.py EquationScene
```

### Graph Visualization

```python
from skutopia import Scene, Axes, FunctionGraph
from skutopia.animation import Create
import numpy as np

class GraphScene(Scene):
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            axis_config={"color": "#3b82f6"}
        )
        
        # Create function graph
        graph = axes.plot(lambda x: x**2, color="#ef4444")
        
        # Animate
        self.play(Create(axes))
        self.play(Create(graph))
        self.wait(2)
```

Render:
```bash
skutopia -pqh graph_scene.py GraphScene
```

### Vector Field (Skutopia Academy Style!)

```python
from skutopia import Scene, VectorField, NumberPlane
from skutopia.animation import Create
import numpy as np

class VectorFieldScene(Scene):
    def construct(self):
        # Create number plane
        plane = NumberPlane()
        
        # Define vector field function
        def field_func(pos):
            x, y = pos[0], pos[1]
            return np.array([y, -x, 0])
        
        # Create vector field
        field = VectorField(field_func, colors=["#3b82f6", "#ef4444"])
        
        # Animate
        self.play(Create(plane))
        self.play(Create(field))
        self.wait(2)
```

Render:
```bash
skutopia -pqh vector_field.py VectorFieldScene
```

---

## ⚙️ Common Commands

### Rendering Options

```bash
# Low quality, fast preview
skutopia -pql scene.py SceneName

# Medium quality
skutopia -pqm scene.py SceneName

# High quality (recommended)
skutopia -pqh scene.py SceneName

# Production quality (slow, best quality)
skutopia -pqp scene.py SceneName

# 4K quality
skutopia -pqk scene.py SceneName

# Render without preview
skutopia -ql scene.py SceneName

# Save last frame as image
skutopia -qh -s scene.py SceneName

# Transparent background
skutopia -pqh --transparent scene.py SceneName
```

### Configuration

```bash
# Show current configuration
skutopia cfg show

# Export configuration
skutopia cfg export

# Write default config file
skutopia cfg write
```

### Help

```bash
# General help
skutopia --help

# Command-specific help
skutopia render --help
skutopia cfg --help
```

---

## 📁 Project Structure

Recommended structure for your Skutopia projects:

```
my-animations/
├── scenes/
│   ├── intro.py
│   ├── chapter1.py
│   └── chapter2.py
├── assets/
│   ├── images/
│   └── audio/
├── media/              # Auto-generated output
│   ├── videos/
│   ├── images/
│   └── Tex/
├── skutopia.cfg        # Your config
└── README.md
```

---

## 🎓 Learning Resources

### Essential Imports

```python
# Core
from skutopia import Scene, ThreeDScene, MovingCameraScene

# Shapes
from skutopia import Circle, Square, Triangle, Rectangle
from skutopia import Line, Arrow, Vector, Dot

# Text & Math
from skutopia import Text, MathTex, Tex

# Graphs & Plots
from skutopia import Axes, NumberPlane, FunctionGraph

# 3D Objects
from skutopia import Sphere, Cube, Cylinder, Cone

# Animations
from skutopia.animation import Create, Write, FadeIn, FadeOut
from skutopia.animation import Transform, ReplacementTransform
from skutopia.animation import MoveToTarget, ApplyMethod

# Colors
from skutopia import RED, BLUE, GREEN, YELLOW, PURPLE, ORANGE
from skutopia import WHITE, BLACK, GRAY
```

### Animation Patterns

```python
# Basic animation
self.play(Create(object))

# Multiple animations simultaneously
self.play(Create(obj1), Write(obj2))

# Sequential animations
self.play(Create(obj1))
self.play(Create(obj2))

# Wait between animations
self.wait(2)  # Wait 2 seconds

# Animation with custom duration
self.play(Create(object), run_time=3)
```

### Positioning

```python
# Absolute positioning
obj.move_to(UP * 2)           # Move up
obj.move_to(RIGHT * 3)        # Move right
obj.move_to(UP * 2 + LEFT)    # Diagonal

# Relative positioning
obj.shift(UP)                 # Shift up
obj.next_to(other_obj, RIGHT) # Place to the right of other_obj

# Alignment
obj.to_edge(UP)               # Move to top edge
obj.to_corner(UL)             # Move to upper-left corner
```

---

## 🔧 Troubleshooting

### "Command not found: skutopia"

**Solution:**
```bash
pip install --force-reinstall -e .
```

Or add Python Scripts to PATH.

### Import errors

**Solution:**
```bash
pip uninstall skutopia
pip install -e .
```

### LaTeX errors

**Solution:** Install LaTeX distribution:
- Windows: MiKTeX or TeX Live
- Mac: MacTeX
- Linux: `sudo apt install texlive-full`

### Slow rendering

**Solutions:**
- Use lower quality: `-ql` instead of `-qh`
- Reduce frame rate in config
- Use simpler objects
- Cache partial renders

---

## 💡 Tips & Tricks

### 1. Use Configuration Files

Create `skutopia.cfg` in your project:
```ini
[CLI]
quality = h
preview = True
frame_rate = 60
```

### 2. Organize Scenes

```python
# One file, multiple scenes
class Scene1(Scene):
    def construct(self):
        # ...

class Scene2(Scene):
    def construct(self):
        # ...
```

Render specific scene:
```bash
skutopia -pql scenes.py Scene1
```

### 3. Use Variables for Consistency

```python
# Define colors/sizes at top
PRIMARY_COLOR = "#3b82f6"
TITLE_SIZE = 48
SUBTITLE_SIZE = 32

class MyScene(Scene):
    def construct(self):
        title = Text("Title", font_size=TITLE_SIZE, color=PRIMARY_COLOR)
        # ...
```

### 4. Preview Quickly, Render in High Quality

```bash
# Quick preview
skutopia -pql scene.py MyScene

# Final render
skutopia -pqh scene.py MyScene
```

---

## 🎯 Next Steps

1. ✅ Complete installation verification
2. ✅ Render your first animation
3. 📚 Explore more examples
4. 🎨 Create custom animations for your content
5. 📖 Read full documentation
6. 🤝 Share your work!

---

## 📞 Get Help

- **Documentation:** Check `REBRANDING_README.md`
- **Verification:** Run `python verify_installation.py`
- **Migration:** See `MIGRATION_GUIDE.md`
- **Examples:** Look in the `examples/` directory (after rebranding)

---

**Happy animating with Skutopia!** 🎬✨

*Created for Skutopia Academy - Making mathematics visual and accessible*
