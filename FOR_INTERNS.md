# 🎓 Welcome to Skutopia - Intern Guide

**Welcome to Skutopia Academy's Animation Platform!**

This is a powerful tool for creating educational mathematics videos for students.

---

## 🚀 Quick Start (3 Steps)

### Step 1: Verify Setup

```powershell
.\scripts\setup.ps1 -Verify
```

All checks should pass ✅

### Step 2: Try an Example

```powershell
cd animations\examples
python -m skutopia -pql 04_vector_fields.py VectorFieldDemo
```

Watch the animation play automatically!

### Step 3: Create Your Own

```powershell
cd ..\projects
copy template.py my_animation.py
# Edit my_animation.py with your code
python -m skutopia -pql my_animation.py MyAnimation
```

---

## 📁 Where to Work

```
✅ animations/projects/     ← CREATE YOUR ANIMATIONS HERE
✅ animations/examples/     ← LEARN FROM THESE EXAMPLES
✅ animations/output/       ← YOUR VIDEOS APPEAR HERE
```

**Don't modify anything outside these folders!**

---

## 📝 Your First Animation

Create a file in `animations/projects/` called `hello.py`:

```python
from skutopia import Scene, Circle, Text
from skutopia.animation.creation import Create, Write

class HelloWorld(Scene):
    def construct(self):
        # Create a circle
        circle = Circle(color="#3b82f6", radius=1.5)
        
        # Create text
        text = Text("Hello from Skutopia!", font_size=48)
        text.next_to(circle, direction=3)  # 3 = UP
        
        # Animate
        self.play(Create(circle))
        self.play(Write(text))
        self.wait(2)
```

**Render it:**
```powershell
python -m skutopia -pql animations\projects\hello.py HelloWorld
```

---

## 🎯 Common Commands

```powershell
# Quick preview (fast, low quality)
python -m skutopia -pql scene.py SceneName

# High quality (for final videos)
python -m skutopia -pqh scene.py SceneName

# Using the quick render script
.\scripts\render.ps1 animations\projects\scene.py SceneName
```

**Quality Options:**
- `-ql` = Low (480p) - Fast for testing
- `-qm` = Medium (720p)
- `-qh` = High (1080p) - **Use this for final videos**
- `-qp` = Production (1440p)

---

## 📚 Learning Resources

### Examples to Study

All in `animations/examples/`:

1. **`01_basic_shapes.py`** - Circles, squares, colors
2. **`02_text_and_math.py`** - Text and equations
3. **`03_transformations.py`** - Moving and morphing
4. **`04_vector_fields.py`** - Vector fields (great for math!)
5. **`05_graphs.py`** - Plotting functions

### Template

Use `animations/projects/template.py` as a starting point:

```powershell
cd animations\projects
copy template.py my_new_project.py
```

---

## 🎨 Common Code Patterns

### Import What You Need

```python
# Basics
from skutopia import Scene, Circle, Square, Text

# Animations
from skutopia.animation.creation import Create, Write
from skutopia.animation.transform import Transform
from skutopia.animation.fading import FadeIn, FadeOut

# Colors
from skutopia import RED, BLUE, GREEN, YELLOW

# Directions
from skutopia import UP, DOWN, LEFT, RIGHT
```

### Create and Animate

```python
class MyScene(Scene):
    def construct(self):
        # 1. Create objects
        circle = Circle(color=BLUE)
        
        # 2. Position them
        circle.shift(UP * 2)  # Move up
        
        # 3. Animate
        self.play(Create(circle))
        
        # 4. Wait
        self.wait(1)
```

---

## 🎓 For Educational Content

### Vector Fields (Perfect for Math!)

```python
from skutopia import Scene, VectorField, NumberPlane
from skutopia.animation.creation import Create
import numpy as np

class MyVectorField(Scene):
    def construct(self):
        # Create grid
        plane = NumberPlane(
            x_range=[-5, 5, 1],
            y_range=[-5, 5, 1]
        )
        
        # Define the field
        def field_function(pos):
            x, y = pos[0], pos[1]
            return np.array([y, -x, 0])  # Rotational field
        
        # Create vector field
        field = VectorField(field_function)
        
        # Animate
        self.play(Create(plane))
        self.play(Create(field))
        self.wait(2)
```

### Math Equations

```python
from skutopia import Scene, MathTex
from skutopia.animation.creation import Write

class EquationScene(Scene):
    def construct(self):
        # LaTeX equation
        equation = MathTex(r"e^{i\pi} + 1 = 0")
        
        self.play(Write(equation))
        self.wait(2)
```

---

## 📊 Project Organization

Organize your work by topic:

```
animations/projects/
├── mathematics/
│   ├── calculus/
│   │   ├── derivatives.py
│   │   └── integrals.py
│   └── algebra/
│       └── equations.py
│
├── physics/
│   └── mechanics/
│
└── general/
    └── intro.py
```

---

## 🎬 Workflow

```
1. Create .py file in animations/projects/
2. Test with: python -m skutopia -pql file.py Scene
3. Iterate and improve
4. Final render: python -m skutopia -pqh file.py Scene
5. Find video in: animations/output/videos/
```

---

## 💡 Tips for Success

1. **Start Simple** - Begin with basic shapes, add complexity gradually
2. **Test Often** - Use `-ql` for quick previews while developing
3. **Study Examples** - Copy patterns from the examples folder
4. **Read Errors** - Error messages are helpful, read them carefully!
5. **Ask Questions** - Don't hesitate to ask for help

---

## 🆘 Common Issues

### "skutopia command not found"
**Solution:** Always use `python -m skutopia` (not just `skutopia`)

### Slow rendering
**Solution:** Use `-ql` for testing, only use `-qh` for final renders

### Import errors
**Solution:** Make sure you're in the right directory and imports are correct

### LaTeX errors
**Solution:** Check your LaTeX syntax in `MathTex()` strings

---

## 📖 Documentation

- **Main Guide:** `README.md`
- **Quick Tutorial:** `GETTING_STARTED.md`
- **Project Structure:** `PROJECT_STRUCTURE.md`
- **Examples:** `animations/examples/`

---

## ✅ Checklist for New Interns

- [ ] Run `.\scripts\setup.ps1 -Verify` - all checks pass
- [ ] Try example: `python -m skutopia -pql animations\examples\01_basic_shapes.py BasicShapes`
- [ ] Read `GETTING_STARTED.md`
- [ ] Copy template and create first animation
- [ ] Render in high quality with `-qh`
- [ ] Find output in `animations\output\videos\`

---

## 🎯 Your Mission

Create **accurate, easy to understand, and visually appealing** educational mathematics content for Zambian students at Skutopia Academy.

Focus on:
- **Clarity** - Make concepts easy to understand
- **Accuracy** - Double-check all mathematics
- **Visual Appeal** - Use colors, smooth animations
- **Engagement** - Keep it interesting!

---

## 📞 Getting Help

1. **Check examples** in `animations/examples/`
2. **Read documentation** - `GETTING_STARTED.md`, `README.md`
3. **Ask your supervisor** - Don't struggle alone!
4. **Test frequently** - Catch errors early

---

## 🎉 You're Ready!

Everything you need is set up and ready to go. Start creating amazing educational content!

**First task:** Try rendering one of the examples, then create your own simple animation.

---

**Welcome to the team!** 🚀

*Skutopia Academy - Empowering education through visualization*
