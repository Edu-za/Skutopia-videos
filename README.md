# Skutopia - Educational Animation Platform

**Create stunning mathematical animations for educational content**

Skutopia is a powerful animation engine designed for creating high-quality educational mathematics videos for Skutopia Academy students in Zambia.

---

## Features

- **Mathematical Animations** - Visualize complex concepts
- **Vector Fields** - Perfect for physics and calculus
- **LaTeX Support** - Beautiful mathematical equations
- **High-Quality Output** - Up to 4K resolution
- **Easy to Learn** - Comprehensive examples and documentation
- **Python-Based** - Industry-standard programming language

---

## Quick Start

### 1. Install Dependencies

**Windows:**
- Python 3.8+ ([Download](https://www.python.org/downloads/))
- Git ([Download](https://git-scm.com/download/win))
- MiKTeX ([Download](https://miktex.org/download))
- FFmpeg ([Download](https://ffmpeg.org/download.html))

**macOS:**
```bash
brew install python git mactex ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt install python3 python3-pip git texlive ffmpeg libcairo2-dev libpango1.0-dev
```

### 2. Clone Repository

```bash
git clone https://github.com/Edu-za/Skutopia-videos.git
cd Skutopia-videos
```

### 3. Install Skutopia

```bash
cd skutopia-project/skutopia
pip install -e .
cd ../..
```

### 4. Verify Installation

**Windows:**
```powershell
.\scripts\setup.ps1 -Verify
```

**macOS/Linux:**
```bash
python3 scripts/verify_installation.py
```

### 5. Create Your First Animation

```bash
cd animations/examples
python -m skutopia -pql 01_basic_shapes.py BasicShapes
```

---

## Documentation

- **[Installation Guide](INSTALLATION.md)** - Complete setup instructions
- **[For Interns](FOR_INTERNS.md)** - Quick start guide for team members
- **[Getting Started](GETTING_STARTED.md)** - Detailed tutorial
- **[Examples](animations/examples/)** - 5 working examples to learn from

---

## Project Structure

```
Skutopia-videos/
├── animations/              # Your workspace
│   ├── projects/            # Create your animations here
│   ├── examples/            # Learning examples
│   └── output/              # Rendered videos
│
├── scripts/                 # Utility scripts
│   ├── render.ps1           # Quick render
│   └── setup.ps1            # Verification
│
├── FOR_INTERNS.md           # Team member guide
├── INSTALLATION.md          # Setup instructions
└── GETTING_STARTED.md       # Tutorial
```

---

## Creating Animations

### Basic Example

Create a file in `animations/projects/`:

```python
from skutopia import Scene, Circle, Text
from skutopia.animation.creation import Create, Write

class HelloWorld(Scene):
    def construct(self):
        circle = Circle(color="#3b82f6")
        text = Text("Hello, Skutopia!", font_size=48)
        text.next_to(circle, direction=3)  # UP
        
        self.play(Create(circle))
        self.play(Write(text))
        self.wait(2)
```

### Render It

```bash
# Quick preview (low quality)
python -m skutopia -pql hello.py HelloWorld

# High quality (for final videos)
python -m skutopia -pqh hello.py HelloWorld
```

### Find Your Video

```
animations/output/videos/hello/1080p60/HelloWorld.mp4
```

---

## Examples Included

1. **Basic Shapes** - Circles, squares, colors
2. **Text & Math** - LaTeX equations
3. **Transformations** - Morphing and movement
4. **Vector Fields** - Perfect for calculus and physics
5. **Graphs** - Function plotting

Try them:
```bash
cd animations/examples
python -m skutopia -pql 04_vector_fields.py VectorFieldDemo
```

---

## Common Commands

```bash
# Quick preview (480p, fast)
python -m skutopia -pql scene.py SceneName

# High quality (1080p)
python -m skutopia -pqh scene.py SceneName

# Production quality (1440p)
python -m skutopia -pqp scene.py SceneName

# Save last frame as image
python -m skutopia -qh -s scene.py SceneName

# Transparent background
python -m skutopia -pqh --transparent scene.py SceneName
```

---

## For Team Members

If you're joining the Skutopia Academy team:

1. **Read:** [FOR_INTERNS.md](FOR_INTERNS.md)
2. **Install:** Follow [INSTALLATION.md](INSTALLATION.md)
3. **Verify:** Run verification script
4. **Learn:** Try the examples
5. **Create:** Use the template in `animations/projects/`

---

## System Requirements

### Minimum
- Python 3.8+
- 4GB RAM
- 2GB storage

### Recommended
- Python 3.11+
- 8GB RAM
- SSD storage
- LaTeX installed

---

## Troubleshooting

### Installation Issues

See [INSTALLATION.md](INSTALLATION.md) for detailed troubleshooting.

### Common Problems

**"skutopia command not found"**
- Use `python -m skutopia` instead

**Import errors**
- Reinstall: `pip install -e . --force-reinstall`

**Slow rendering**
- Use `-ql` for testing, `-qh` only for finals

**LaTeX errors**
- Ensure MiKTeX/MacTeX/TeXLive is installed

---

## Contributing

This project is for Skutopia Academy team members. To contribute:

1. Create animations in `animations/projects/`
2. Test thoroughly with `-ql` and `-qh`
3. Document your work
4. Share with the team

---

## Support

- **Documentation:** Check the guides in this repository
- **Examples:** Study `animations/examples/`
- **Issues:** Contact your supervisor
- **Questions:** Ask the team!

---

## License

MIT License - See LICENSE file for details.

Based on Manim Community Edition, with gratitude to the Manim Community.

---

## About Skutopia Academy

Skutopia Academy creates high-quality educational content for students in Zambia, focusing on mathematics and science visualization.

**Mission:** Empowering education through visualization

---

## Quick Links

- [Installation Guide](INSTALLATION.md)
- [For Interns](FOR_INTERNS.md)
- [Getting Started](GETTING_STARTED.md)
- [Examples](animations/examples/)
- [Template](animations/projects/template.py)

---

**Start creating amazing educational content today!**

*Skutopia - The Success Academy*
