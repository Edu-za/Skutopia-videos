# Skutopia

**Skutopia** is a mathematical animation engine designed for creating educational content, 
particularly for Skutopia Academy's educational videos for Zambian students.

## About

Skutopia is based on [Manim Community Edition](https://github.com/ManimCommunity/manim), 
released under the MIT license. We are grateful to the Manim Community for their excellent work.

## Key Features

- Programmatic animation creation using Python
- High-quality mathematical visualizations
- Extensive library of pre-built objects and animations
- LaTeX integration for mathematical notation
- Export to various video formats

## Installation

```bash
pip install skutopia
```

Or install from source:

```bash
git clone https://github.com/YOUR_USERNAME/skutopia.git
cd skutopia
pip install -e .
```

## Quick Start

```python
from skutopia import Scene, Circle
from skutopia.animation import Create

class MyScene(Scene):
    def construct(self):
        circle = Circle()
        self.play(Create(circle))
```

Render your scene:

```bash
skutopia -pql my_scene.py MyScene
```

## Documentation

For full documentation, visit [your documentation site].

## Attribution

This project is a fork of Manim Community Edition, created and maintained by the Manim Community.
Original project: https://github.com/ManimCommunity/manim

Skutopia maintains the same MIT license and adds educational features specific to 
Skutopia Academy's mission.

## License

MIT License - See LICENSE file for details.

## Contributing

Contributions are welcome! Please see CONTRIBUTING.md for guidelines.

---

*Skutopia is developed for educational purposes as part of Skutopia Academy.*
