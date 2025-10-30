"""
Basic Shapes Example
====================
Learn how to create and animate basic geometric shapes.

Render: python -m skutopia -pql animations/examples/01_basic_shapes.py BasicShapes
"""

from skutopia import Scene, Circle, Square, Triangle, Rectangle
from skutopia.animation.creation import Create
from skutopia.animation.fading import FadeOut
from skutopia import RED, BLUE, GREEN, YELLOW, PURPLE


class BasicShapes(Scene):
    """Demonstrates basic shape creation and animation."""
    
    def construct(self):
        # Create shapes with different colors
        circle = Circle(radius=1, color=BLUE)
        square = Square(side_length=2, color=RED)
        triangle = Triangle(color=GREEN)
        rectangle = Rectangle(width=3, height=1.5, color=YELLOW)
        
        # Position shapes
        circle.shift(3 * LEFT + 2 * UP)
        square.shift(3 * RIGHT + 2 * UP)
        triangle.shift(3 * LEFT + 2 * DOWN)
        rectangle.shift(3 * RIGHT + 2 * DOWN)
        
        # Animate creation
        self.play(Create(circle))
        self.play(Create(square))
        self.play(Create(triangle))
        self.play(Create(rectangle))
        
        self.wait(2)
        
        # Fade out all
        self.play(
            FadeOut(circle),
            FadeOut(square),
            FadeOut(triangle),
            FadeOut(rectangle)
        )
