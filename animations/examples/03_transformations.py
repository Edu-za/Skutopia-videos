"""
Transformations Example
=======================
Learn how to transform objects (morph, move, rotate).

Render: python -m skutopia -pql animations/examples/03_transformations.py Transformations
"""

from skutopia import Scene, Circle, Square, Star
from skutopia.animation.creation import Create
from skutopia.animation.transform import Transform, ReplacementTransform
from skutopia.animation.rotation import Rotate
from skutopia import RED, BLUE, GREEN, PI


class Transformations(Scene):
    """Demonstrates various transformations."""
    
    def construct(self):
        # Create initial shape
        circle = Circle(color=BLUE)
        
        # Show circle
        self.play(Create(circle))
        self.wait(0.5)
        
        # Transform to square
        square = Square(color=RED)
        self.play(Transform(circle, square))
        self.wait(0.5)
        
        # Transform to star
        star = Star(color=GREEN)
        self.play(Transform(circle, star))
        self.wait(0.5)
        
        # Rotate the star
        self.play(Rotate(circle, angle=2*PI, run_time=2))
        self.wait(1)
