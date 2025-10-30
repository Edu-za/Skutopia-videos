"""
Text and Math Example
=====================
Learn how to add text and LaTeX mathematical equations.

Render: python -m skutopia -pql animations/examples/02_text_and_math.py TextAndMath
"""

from skutopia import Scene, Text, MathTex
from skutopia.animation.creation import Write
from skutopia.animation.fading import FadeIn, FadeOut
from skutopia import UP, DOWN


class TextAndMath(Scene):
    """Demonstrates text and mathematical notation."""
    
    def construct(self):
        # Create title
        title = Text("Mathematical Equations", font_size=48, color="#3b82f6")
        title.to_edge(UP)
        
        # Create equations
        equation1 = MathTex(r"e^{i\pi} + 1 = 0")
        equation2 = MathTex(r"\int_{-\infty}^{\infty} e^{-x^2} dx = \sqrt{\pi}")
        equation3 = MathTex(r"\nabla \times \vec{E} = -\frac{\partial \vec{B}}{\partial t}")
        
        # Position equations
        equation1.shift(1 * UP)
        equation2.shift(0 * UP)
        equation3.shift(1 * DOWN)
        
        # Animate
        self.play(Write(title))
        self.wait(0.5)
        
        self.play(Write(equation1))
        self.wait(1)
        
        self.play(Write(equation2))
        self.wait(1)
        
        self.play(Write(equation3))
        self.wait(2)
        
        # Clean up
        self.play(
            FadeOut(title),
            FadeOut(equation1),
            FadeOut(equation2),
            FadeOut(equation3)
        )
