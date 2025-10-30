"""
Animation Template
==================
Use this as a starting point for your animations.

Instructions:
1. Copy this file and rename it
2. Rename the class
3. Add your animation code in construct()
4. Render: python -m skutopia -pql animations/projects/your_file.py YourClassName

Author: Skutopia Academy
Date: 2025
"""

from skutopia import Scene, Circle, Square, Text
from skutopia.animation.creation import Create, Write
from skutopia.animation.transform import Transform
from skutopia.animation.fading import FadeIn, FadeOut
from skutopia import UP, DOWN, LEFT, RIGHT
from skutopia import RED, BLUE, GREEN, YELLOW, PURPLE


class MyAnimation(Scene):
    """
    Describe what your animation does here.
    """
    
    def construct(self):
        """
        Main animation logic goes here.
        """
        
        # Example: Create a title
        title = Text("My Animation", font_size=48, color=BLUE)
        title.to_edge(UP)
        
        # Example: Create a shape
        circle = Circle(color=RED)
        
        # Example: Animate
        self.play(Write(title))
        self.wait(0.5)
        
        self.play(Create(circle))
        self.wait(1)
        
        # Add your animation code here
        # ...
        
        # Clean up
        self.play(FadeOut(title), FadeOut(circle))


# You can add multiple scenes in one file
class AnotherAnimation(Scene):
    """Another scene example."""
    
    def construct(self):
        square = Square(color=GREEN)
        self.play(Create(square))
        self.wait(2)
